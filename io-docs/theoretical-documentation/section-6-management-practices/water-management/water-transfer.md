# Water Transfer

A managed transfer moves water from a source to a place of use or a downstream receiving point. For example, a reservoir can supply a demand elsewhere in the watershed, or a channel can receive a managed return. Demand can be set by a rule based on current model conditions. Supply depends on the source and applicable withdrawal limits.

The maximum delivery rate can be converted to a daily volume and used to limit the demand.

$$
D = \min(D_{\mathrm{rule}},\,86400\,q_{\mathrm{max}}) \qquad \text{6:2.4.1}
$$

where:

- $D$ is the daily demand after the rate limit (m³).
- $D_{\mathrm{rule}}$ is the requested daily volume from the rule (m³).
- $q_{\mathrm{max}}$ is the maximum delivery rate ($\text{m}^3/\text{s}$).

The factor 86400 is the number of seconds in a day. With no demand rule, the maximum rate gives the daily demand.

Each source can be assigned a share of that demand.

$$
D_i = f_i D \qquad \text{6:2.4.2}
$$

where:

- $D_i$ is the daily withdrawal target for source $i$ (m³).
- $f_i$ is the dimensionless share assigned to that source.
- $D$ is the daily demand after the rate limit (m³).

For an eligible reservoir source, withdrawal is limited by the available volume. Ineligible sources supply zero for this withdrawal.

$$
W_i =
\begin{cases}
\min(V_i,\,D_i), & V_i > V_{\mathrm{min},i}\\
0, & V_i \le V_{\mathrm{min},i}
\end{cases} \qquad \text{6:2.4.3}
$$

where:

- $W_i$ is the daily withdrawal from reservoir $i$ ($\text{m}^3$).
- $V_i$ is its available storage (m³).
- $D_i$ is the daily withdrawal target for source $i$ (m³).
- $V_{\mathrm{min},i}$ is the reservoir storage threshold for eligibility (m³).

The threshold determines whether withdrawal begins. This rule can leave storage below the threshold after withdrawal.

A receiving point can take a share of the volume available to return after use or conveyance.

$$
R_j = g_j V_{\mathrm{ret}} \qquad \text{6:2.4.4}
$$

where:

- $R_j$ is the daily volume assigned to receiving point $j$ (m³).
- $g_j$ is that point's dimensionless return fraction.
- $V_{\mathrm{ret}}$ is the daily volume available for return (m³).

Ordinary routing also moves water between objects. It sends a specified fraction of a selected outflow hydrograph along each connection, as described in [Point Source Loadings](point-source-loadings.md), and can operate alongside managed transfers. See the companion section on [Water Allocation Balance and Conveyance Losses](water-allocation-balance.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:2.4.1 Rate-limited daily demand | $D = \min(D_{\mathrm{rule}},\,86400\,q_{\mathrm{max}})$ | **Direct**. Applies the daily rate conversion and cap. [wallo_start_day.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L149-L163) |
| 6:2.4.2 Source share | $D_i = f_i D$ | **Direct**. Multiplies demand by a fixed or table-driven fraction. Compensation uses a separate withdrawal target. [wallo_start_day.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L166-L185) [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L26-L37) |
| 6:2.4.3 Reservoir withdrawal | Smaller of $V_i$ and $D_i$ when $V_i > V_{\mathrm{min},i}$, otherwise 0 | **Direct**. Tests against a fraction of principal storage and bounds the removed share between zero and one. [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L100-L109) |
| 6:2.4.4 Return to a receiving point | $R_j = g_j V_{\mathrm{ret}}$ | **Modified**. Ordinary return multiplies by the receiving fraction. Treatment delivery uses the already-computed hydrograph for each receiving point. [wallo_return.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L23-L41) |
| Reservoir minimum as a post-withdrawal reserve | Not an equation | **Not implemented**. The minimum is tested before withdrawal and is not subtracted from the available volume. [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L100-L109) |
| Ordinary hydrograph routing | Not an equation | **Direct**. Non-HRU receivers sum the specified fractions of incoming hydrographs. HRUs route incoming components separately. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L109-L137) [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L176-L188) |
| Small channel-transfer buffer cutoff | Not an equation | **Code-only safeguard**. The channel adds and clears the transfer buffer when its volume exceeds $10^{-6}$ m³. [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L80-L89) |
| Pipe-loss scaling in the active delivery and return path | Not an equation | **Not implemented**. The routine is present and its only call is inactive. [wallo_transfer.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_transfer.f90#L21-L31) [wallo_return.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L16-L25) |
| Legacy daily watershed transfer command | Not an equation | **Not implemented**. Allocation uses place-of-use and diversion inputs, with ordinary flow routed over object connections. [water_allocation_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_allocation_read.f90#L38-L49) [water_allocation_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_allocation_read.f90#L192-L205) [hyd_connect.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hyd_connect.f90#L367-L381) |

#### Demand, withdrawal and delivery

The `water_rights` record in `file.cio` supplies separate place-of-use and point-of-diversion files, with defaults `place_of_use.wro` and `point_of_diver.wro`. The place-of-use file associates source and receiving-point records with a destination. The point-of-diversion file identifies the source object and the places it supplies. [readcio_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/readcio_read.f90#L63-L65) [input_file_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/input_file_module.f90#L144-L147) [water_allocation_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_allocation_read.f90#L38-L49) [water_allocation_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_allocation_read.f90#L93-L107) [water_allocation_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_allocation_read.f90#L211-L224)

Daily setup takes a configured maximum rate or evaluates a demand table and caps its result by that rate. A `wallo_dmd` action can set a constant volume or compute a positive reservoir fill deficit from a target fraction of principal or emergency storage. Daily source targets use fixed or table-driven fractions. Reservoir sources invoke allocation after adding routed inflow. Simplified channel sources invoke allocation against routed outflow before publishing that outflow. [wallo_start_day.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L149-L185) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L189-L221) [res_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L53-L69) [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L330-L338)

[wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L100-L109)

```fortran
      case ("res")
        res_min = pou(ipou)%pod(pod_num)%const_min * res_ob(j)%pvol
        !! check if withdrawal takes storage below the minimum
        if (res(j)%flo > res_min) then
          rto = wdraw_max / res(j)%flo
          rto = Min(1., rto)
          rto = Max(0., rto)
          outflo_om = rto * res(j)
          res(j) = (1. - rto) * res(j)
        end if
```

The controller calls delivery and return for completed places of use. Direct reservoir delivery adds the combined withdrawal hydrograph to storage. Direct channel delivery and channel returns add to a transfer buffer consumed when the channel next processes inflow. Returns for ordinary places of use use the receiving-point fraction. Treatment plants use the receiving-point hydrographs computed in treatment. The ordinary connectivity path comes from the outgoing connection fraction and incoming hydrograph type. For a non-HRU receiver, the routing loop accumulates the apportioned inflows. [wallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L59-L68) [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L103-L114) [wallo_return.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L16-L45) [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L80-L89) [hyd_connect.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hyd_connect.f90#L367-L381) [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L109-L118) [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L184-L188)

[wallo_return.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L23-L28)

```fortran
          !! water transfer to POR
          if (pou(ipou)%typ /= "wtp") then
            poud_om(ipou)%por(ipor) =  pou(ipou)%por(ipor)%frac * poud_om(ipou)%pors
            !! wtp may have different treatment for each POR - don't use fraction
            !! just use the amount of water that is treated for each POR (poud_om(ipou)%por(ipor))
          end if
```

Pipe-loss scaling appears in [wallo_transfer.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_transfer.f90#L21-L31). Its only call site is commented out, so the displayed delivery and return paths do not apply that scaling. Canals are a separate active delivery case with a canal storage balance. [wallo_return.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L16-L25) [wallo_pou_deliv.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L137-L141)

#### Source-level balance concerns

In the current SWAT+ source, the channel withdrawal reduces the published water volume after copying the withdrawn hydrograph, but leaves the other fields of the remaining hydrograph unscaled in that block. The aquifer branch computes delivered volume from storage after it has already been reduced. These are suspected mass-balance bugs. [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L72-L85) [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L330-L338) [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L111-L124)

A completed place of use can be visited again by later source calls on the same day. The controller scans all completed places and leaves their completion flags and accumulated hydrographs set after delivery and return, which can deliver the same water again. Daily setup also calls allocation for outside sources, towers and unlimited sources before it resets completion flags and sets the new day's targets. [wallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L30-L68) [wallo_start_day.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L33-L48) [wallo_start_day.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L87-L92) [wallo_start_day.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L110-L152)

#### Input parameter mapping

- Point-of-diversion links: `pod` source object and served places of use. Input: [point_of_diver.wro](../../../introduction-1/water-allocation/point_of_diver.wro/README.md)
- Place-of-use destination, rate, and demand rule: `pou`, `rate_max`, `dtbl_mx`, `flo_con` rules. Input: [place_of_use.wro](../../../introduction-1/water-allocation/place_of_use.wro/README.md), [rate_max](../../../introduction-1/water-allocation/place_of_use.wro/rate_max.md), [dtbl_mx](../../../introduction-1/water-allocation/place_of_use.wro/dtbl_mx.md), [flo_con.dtl](../../../introduction-1/decision-tables/flo_con.dtl/README.md)
- Source share and eligibility threshold: `pod_frac`, `const_min` (`const_min * pvol` for reservoirs). Input: [pod_frac](../../../introduction-1/water-allocation/place_of_use.wro/pod_frac.md), [pod_const_min](../../../introduction-1/water-allocation/place_of_use.wro/pod_const_min.md)
- Ordinary receiving-point type and fraction: `por_typ`, `por_frac`. Input: [por_typ](../../../introduction-1/water-allocation/place_of_use.wro/por_typ.md), [por_frac](../../../introduction-1/water-allocation/place_of_use.wro/por_frac.md)
- Canal conveyance and pipe loss fraction: Canal balance parameters; `loss_fr` (transfer routine uncalled). Input: [water_canal.wal](../../../introduction-1/water-allocation/water_canal.wal/README.md), [loss_fr](../../../introduction-1/water-allocation/water_pipe.wal/loss_fr.md)
- Ordinary object connectivity fractions: Outgoing connection `frac` and hydrograph type. Input: [connectivity](../../../introduction-1/connectivity/README.md), [frac](../../../introduction-1/connectivity/hru.con/frac.md)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $D$, $D_{\mathrm{rule}}$ ($\text{m}^3$) | `pou(ipou)%demand`, `dmd_m3` | Set in `wallo_start_day` |
| $q_{\mathrm{max}}$ ($\text{m}^3/\text{s}$) | `pou(ipou)%rate_max` | [rate\_max](../../../introduction-1/water-allocation/place_of_use.wro/rate_max.md) in `place_of_use.wro` |
| $D_i$ ($\text{m}^3$) | `pou(ipou)%pod(ipod)%duty` | Set in `wallo_start_day` |
| $f_i$ | `pou(ipou)%pod(ipod)%frac` | [pod\_frac](../../../introduction-1/water-allocation/place_of_use.wro/pod_frac.md) in `place_of_use.wro` |
| $W_i$ ($\text{m}^3$) | `outflo_om%flo` | Share `rto` of the reservoir hydrograph |
| $V_i$, $V_{\mathrm{min},i}$ ($\text{m}^3$) | `res(j)%flo`, `res_min` | Threshold from [pod\_const\_min](../../../introduction-1/water-allocation/place_of_use.wro/pod_const_min.md) times principal volume |
| $R_j$, $V_{\mathrm{ret}}$ ($\text{m}^3$) | `poud_om(ipou)%por(ipor)`, `poud_om(ipou)%pors` | Full hydrographs, not volume alone |
| $g_j$ | `pou(ipou)%por(ipor)%frac` | [por\_frac](../../../introduction-1/water-allocation/place_of_use.wro/por_frac.md) in `place_of_use.wro` |

### Changes from SWAT 2009

SWAT 2009 used a `.fig` watershed configuration command for daily water transfers between reaches and reservoirs. It could request a source fraction, a volume to leave in the source, or a fixed transfer volume. It recorded monthly consumptive withdrawals in `.wus` for ponds, reaches and aquifers, and in `.res` for reservoirs. SWAT+ reads separate place-of-use and point-of-diversion files for managed movements rather than a single `water_allocation.wlo` input. An ordinary routing connection can also pass a share of an object's outflow downstream.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:2.4 and §6:2.5. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Bieger, K., J.G. Arnold, H. Rathjens, M.J. White, D.D. Bosch, P.M. Allen, M. Volk, and R. Srinivasan. 2017. Introduction to SWAT+, a completely restructured version of the Soil and Water Assessment Tool. _Journal of the American Water Resources Association_ 53(1):115–130. doi:10.1111/1752-1688.12482.
