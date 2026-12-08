# Water Transfer

A managed transfer moves water from a source to a place of use or a downstream receiving point. For example, a reservoir can supply a demand elsewhere in the watershed, or a channel can receive a managed return. Demand can be set by a rule based on current model conditions. Supply depends on the source and applicable withdrawal limits.

The maximum delivery rate can be converted to a daily volume and used to limit the demand.

$$
D = \min(D_{\mathrm{rule}},\,86400\,q_{\mathrm{max}})
$$

where $D$ is the daily demand after the rate limit (m³), $D_{\mathrm{rule}}$ is the requested daily volume from the rule (m³), and $q_{\mathrm{max}}$ is the maximum rate (m³/s). The factor 86400 is the number of seconds in a day. With no demand rule, the maximum rate gives the daily demand.

Each source can be assigned a share of that demand.

$$
D_i = f_i D
$$

where $D_i$ is the daily withdrawal target for source $i$ (m³), $f_i$ is the dimensionless share assigned to that source, and $D$ is the total daily demand after the rate limit (m³).

For an eligible reservoir source, withdrawal is limited by the available volume. Ineligible sources supply zero for this withdrawal.

$$
W_i =
\begin{cases}
\min(V_i,\,\max(0,D_i)), & V_i > V_{\mathrm{min},i}\\
0, & V_i \le V_{\mathrm{min},i}
\end{cases}
$$

where $W_i$ is the ordinary daily withdrawal from reservoir $i$ (m³), $V_i$ is its available storage (m³), $D_i$ is its daily withdrawal target (m³), and $V_{\mathrm{min},i}$ is the reservoir storage threshold for eligibility (m³). The threshold determines whether withdrawal begins. This rule can leave storage below the threshold after withdrawal.

A receiving point can take a share of the volume available to return after use or conveyance.

$$
R_j = g_j V_{\mathrm{ret}}
$$

where $R_j$ is the daily volume assigned to receiving point $j$ (m³), $g_j$ is that point's dimensionless return fraction, and $V_{\mathrm{ret}}$ is the daily volume available for return (m³).

Ordinary routing also moves water between objects. It sends a specified fraction of a selected outflow hydrograph along each connection. It can operate alongside managed transfers.

$$
V_{\mathrm{in},j} = \sum_i a_{ij} V_{\mathrm{out},i}
$$

where $V_{\mathrm{in},j}$ is the daily volume arriving at receiving object $j$ by ordinary routing (m³), $a_{ij}$ is the dimensionless routing fraction for the connection from source $i$ to receiver $j$, and $V_{\mathrm{out},i}$ is the daily volume in the selected outflow from source $i$ (m³). See the companion section on [Water Allocation Balance and Conveyance Losses](water-allocation-balance.md).

### Source Code Implementation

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

In `43ce5456`, the channel withdrawal reduces the published water volume after copying the withdrawn hydrograph, but leaves the other fields of the remaining hydrograph unscaled in that block. The aquifer branch computes delivered volume from storage after it has already been reduced. These are suspected mass-balance bugs. [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L72-L85) [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L330-L338) [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L111-L124)

A completed place of use can be visited again by later source calls on the same day. The controller scans all completed places and leaves their completion flags and accumulated hydrographs set after delivery and return, which can deliver the same water again. Daily setup also calls allocation for outside sources, towers and unlimited sources before it resets completion flags and sets the new day's targets. [wallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L30-L68) [wallo_start_day.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L33-L48) [wallo_start_day.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L87-L92) [wallo_start_day.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L110-L152)

#### Input parameter mapping

| Input | How SWAT+ uses it |
| --- | --- |
| [Point of diversion](../../../introduction-1/water-allocation/point_of_diver.wro/README.md) | Identifies the source object and the places of use it supplies. |
| [Place of use](../../../introduction-1/water-allocation/place_of_use.wro/README.md), [maximum rate](../../../introduction-1/water-allocation/place_of_use.wro/rate_max.md), [demand table](../../../introduction-1/water-allocation/place_of_use.wro/dtbl_mx.md), [flow decision tables](../../../introduction-1/decision-tables/flo_con.dtl/README.md) | Define the delivery destination, rate limit, and optional rule for demand. |
| [Source fraction](../../../introduction-1/water-allocation/place_of_use.wro/pod_frac.md), [minimum source threshold](../../../introduction-1/water-allocation/place_of_use.wro/pod_const_min.md) | Set the source share and the eligibility threshold. Reservoir eligibility uses the threshold as a fraction of principal storage. |
| [Receiving type](../../../introduction-1/water-allocation/place_of_use.wro/por_typ.md), [receiving fraction](../../../introduction-1/water-allocation/place_of_use.wro/por_frac.md) | Specify the kind of receiving object and its share of return water for the ordinary return path. |
| [Canal definition](../../../introduction-1/water-allocation/water_canal.wal/README.md), [pipe loss fraction](../../../introduction-1/water-allocation/water_pipe.wal/loss_fr.md) | Canal delivery calls the canal balance. Pipe loss is read, but its transfer calculation is dormant at this revision. |
| [Object connectivity](../../../introduction-1/connectivity/README.md), [routing fraction example](../../../introduction-1/connectivity/hru.con/frac.md) | Specify ordinary routed flow paths and their fractions. |

#### Equation-to-code status

| Equation or behavior | Status | Implementation at 43ce5456 |
| --- | --- | --- |
| Rate-limited daily demand | Direct | Applies the daily rate conversion and cap. [wallo_start_day.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L149-L163) |
| Source share of daily demand | Direct | Multiplies demand by a fixed or table-driven fraction. Compensation uses a separate withdrawal target. [wallo_start_day.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L166-L185) [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L26-L37) |
| Ordinary reservoir withdrawal | Direct | Tests against a fraction of principal storage and bounds the removed share between zero and one. [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L100-L109) |
| Reservoir minimum as a post-withdrawal reserve | Not implemented | The minimum is tested before withdrawal and is not subtracted from the available volume. [wallo_withdraw.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L100-L109) |
| Receiving-point fraction | Modified | Ordinary return multiplies by the receiving fraction. Treatment delivery uses the already-computed hydrograph for each receiving point. [wallo_return.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L23-L41) |
| Ordinary hydrograph routing | Direct | Non-HRU receivers sum the specified fractions of incoming hydrographs. HRUs route incoming components separately. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L109-L137) [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L176-L188) |
| Small channel-transfer buffer cutoff | Code-only safeguard | The channel adds and clears the transfer buffer when its volume exceeds $10^{-6}$ m³. [sd_channel_control3.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L80-L89) |
| Pipe-loss scaling in the active delivery and return path | Not implemented | The routine is present and its only call is inactive. [wallo_transfer.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_transfer.f90#L21-L31) [wallo_return.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L16-L25) |
| Legacy daily watershed transfer command | Not implemented | Allocation uses place-of-use and diversion inputs, with ordinary flow routed over object connections. [water_allocation_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_allocation_read.f90#L38-L49) [water_allocation_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_allocation_read.f90#L192-L205) [hyd_connect.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hyd_connect.f90#L367-L381) |

### Changes from SWAT 2009

SWAT 2009 used a `.fig` watershed configuration command for daily water transfers between reaches and reservoirs. It could request a source fraction, a volume to leave in the source, or a fixed transfer volume. It recorded monthly consumptive withdrawals in `.wus` for ponds, reaches and aquifers, and in `.res` for reservoirs. At `43ce5456`, SWAT+ reads the separate place-of-use and point-of-diversion files for managed movements. The reader has no `water_allocation.wlo` input. An ordinary routing connection can also pass a share of an object's outflow downstream.

### Related literature

- **Tier A (Primary checked).** Neitsch et al. (2011), sections 6:2.4 and 6:2.5, describes the legacy transfer and consumptive-use rules in prose without numbered equations. Included in the [theory references](../../references.md). [SWAT 2009 Theoretical Documentation, pp. 378–379](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=405).
- **Tier D (SWAT+ module paper).** Bieger et al. (2017) describes spatial objects, flow connections and the connection of managed flow systems to the stream network. The allocation rules above follow the pinned source. Included in the [theory references](../../references.md). [Introduction to SWAT+](https://doi.org/10.1111/1752-1688.12482).
- **Tier E (Code-only safeguard).** Withdrawal fraction bounds and the channel-buffer cutoff are implementation details of the pinned source.
