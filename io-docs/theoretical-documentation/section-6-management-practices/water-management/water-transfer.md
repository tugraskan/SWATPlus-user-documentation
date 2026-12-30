# Water Transfer

A managed transfer moves water from a source to a place of use or a downstream receiving point—for example, from a reservoir to meet an off-site demand, or into a channel as a managed return flow. Demand can be set by a rule based on current watershed conditions, and actual delivery depends on source availability and applicable withdrawal limits.

The maximum delivery rate is converted to a daily volume to bound the daily demand:

$$
D = \min\!\left(D_{\text{rule}},\, 86400\,q_{\text{max}}\right)
$$

where:

* $D$ is the daily demand after applying the maximum rate limit ($\text{m}^3$),
* $D_{\text{rule}}$ is the requested daily volume from the demand rule ($\text{m}^3$),
* $q_{\text{max}}$ is the maximum delivery rate ($\text{m}^3/\text{s}$), and
* $86400$ is the number of seconds per day.

When no demand rule is specified, the maximum rate alone defines the daily demand. Each assigned source receives a share of that demand:

$$
D_i = f_i D
$$

where:

* $D_i$ is the daily withdrawal target for source $i$ ($\text{m}^3$),
* $f_i$ is the share of daily demand assigned to source $i$ (dimensionless), and
* $D$ is the total daily demand after the rate limit ($\text{m}^3$).

For an eligible reservoir source, withdrawal is limited by available storage; ineligible sources supply zero:

$$
W_i =
\begin{cases}
\min\!\left(V_i,\, \max(0, D_i)\right), & V_i > V_{\text{min},i} \\
0, & V_i \le V_{\text{min},i}
\end{cases}
$$

where:

* $W_i$ is the ordinary daily withdrawal from reservoir $i$ ($\text{m}^3$),
* $V_i$ is the available storage in reservoir $i$ ($\text{m}^3$),
* $D_i$ is the daily withdrawal target for source $i$ ($\text{m}^3$), and
* $V_{\text{min},i}$ is the reservoir storage threshold for withdrawal eligibility ($\text{m}^3$).

After use or conveyance, each ordinary receiving point receives a fraction of the volume available for return:

$$
R_j = g_j V_{\text{ret}}
$$

where:

* $R_j$ is the daily volume assigned to receiving point $j$ ($\text{m}^3$),
* $g_j$ is the return fraction for receiving point $j$ (dimensionless), and
* $V_{\text{ret}}$ is the daily volume available for return ($\text{m}^3$).

Alongside managed transfers, ordinary object routing directs a specified fraction of an outflow hydrograph along each watershed connection:

$$
V_{\text{in},j} = \sum_i a_{ij} V_{\text{out},i}
$$

where:

* $V_{\text{in},j}$ is the daily volume arriving at non-HRU receiving object $j$ via ordinary routing ($\text{m}^3$),
* $a_{ij}$ is the routing fraction for the connection from source $i$ to receiver $j$ (dimensionless), and
* $V_{\text{out},i}$ is the daily volume in the selected outflow hydrograph from source $i$ ($\text{m}^3$).

See [Water Allocation Balance and Conveyance Losses](water-allocation-balance.md) for the broader allocation balance across sources, uses, and conveyance objects.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Rate-limited daily demand $D$ | Unnumbered | Direct in [`wallo_start_day.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L150-L162). |
| Source share of demand $D_i$ | Unnumbered | Direct in [`wallo_start_day.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L167-L185); fixed or decision-table fraction (compensation uses unmet demand in `wallo_withdraw`). |
| Reservoir withdrawal $W_i$ | Unnumbered | Direct in [`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L100-L109); `const_min * pvol` acts only as a pre-withdrawal eligibility threshold, not a post-withdrawal reserve. |
| Receiving-point return $R_j$ | Unnumbered | Modified in [`wallo_return.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L24-L28); `wtp` places of use bypass `por%frac` and deliver precomputed per-POR hydrographs. |
| Ordinary hydrograph routing $V_{\text{in},j}$ | Unnumbered | Direct for non-HRU receivers in [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L109-L114) and [`command.f90#L184-L189`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L184-L189); HRUs split incoming components separately (`#L118-L182`). |

#### Demand, withdrawal, delivery, and balance concerns

[`readcio_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/readcio_read.f90#L63-L65) reads the `water_rights` filenames (defaulting to `place_of_use.wro` and `point_of_diver.wro` in [`input_file_module.f90#L144-L148`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/input_file_module.f90#L144-L148)), parsed by [`water_allocation_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_allocation_read.f90#L38-L49) (`#L93-L108`, `#L192-L226`). Each day, [`wallo_start_day.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L149-L186) initializes daily demand (optionally calling `wallo_dmd` in [`actions.f90#L190-L221`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L190-L221)), caps it by `rate_max * 86400.`, and allocates source targets.

Reservoir sources invoke `wallo_control` after adding routed inflow ([`res_control.f90#L58-L69`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L58-L69)), while simplified channels invoke it against `ht2` before publishing `ob(icmd)%hd(1)` ([`sd_channel_control3.f90#L332-L338`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L332-L338)). For reservoirs, [`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L100-L109) tests storage strictly above `const_min * pvol` without reserving that floor:

[`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L100-L109)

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

[`wallo_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L59-L68) calls [`wallo_pou_deliv.f90#L103-L145`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_pou_deliv.f90#L103-L145) and [`wallo_return.f90#L16-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L16-L48) for completed places of use. Channel deliveries and returns accumulate in `ob(iob)%trans` and enter inflow when `trans%flo > 1.e-6` ([`sd_channel_control3.f90#L80-L90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L80-L90)). Ordinary returns apportion `poud_om(ipou)%pors` by `por%frac`:

[`wallo_return.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L23-L28)

```fortran
          !! water transfer to POR
          if (pou(ipou)%typ /= "wtp") then
            poud_om(ipou)%por(ipor) =  pou(ipou)%por(ipor)%frac * poud_om(ipou)%pors
            !! wtp may have different treatment for each POR - don't use fraction
            !! just use the amount of water that is treated for each POR (poud_om(ipou)%por(ipor))
          end if
```

Pipe-loss scaling exists in [`wallo_transfer.f90#L21-L34`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_transfer.f90#L21-L34), but its only call site at [`wallo_return.f90#L21`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_return.f90#L21) is commented out. Ordinary object connectivity is resolved in [`hyd_connect.f90#L365-L384`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hyd_connect.f90#L365-L384) and routed in [`command.f90#L109-L139`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L109-L139) (`#L176-L189`).

Known defects in these routines are recorded in [MODEL_ISSUES.md](../../../../MODEL_ISSUES.md): channel withdrawal scales `ht2%flo` without scaling sediment or nutrient masses ([`wallo_withdraw.f90#L73-L85`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L73-L85)); aquifer withdrawal reduces `aqu_d` before computing `outflo_om` ([`wallo_withdraw.f90#L112-L124`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_withdraw.f90#L112-L124)); completed places of use are re-delivered on later source calls ([`wallo_control.f90#L59-L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L59-L68)); `wallo_start_day` runs early-day sources before setting daily targets ([`wallo_start_day.f90#L33-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L33-L48), [`#L87-L92`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_start_day.f90#L87-L92)); `water_allocation_read` reads POR `num` twice instead of `typ_num` ([`water_allocation_read.f90#L103-L108`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/water_allocation_read.f90#L103-L108)); and reservoir `const_min` acts only as an eligibility check.

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Point-of-diversion links | `pod` source object and served places of use | Input ([point_of_diver.wro](../../../introduction-1/water-allocation/point_of_diver.wro/README.md)) |
| Place-of-use destination, rate, and demand rule | `pou`, `rate_max`, `dtbl_mx`, `flo_con` rules | Input ([place_of_use.wro](../../../introduction-1/water-allocation/place_of_use.wro/README.md), [rate_max](../../../introduction-1/water-allocation/place_of_use.wro/rate_max.md), [dtbl_mx](../../../introduction-1/water-allocation/place_of_use.wro/dtbl_mx.md), [flo_con.dtl](../../../introduction-1/decision-tables/flo_con.dtl/README.md)) |
| Source share and eligibility threshold | `pod_frac`, `const_min` (`const_min * pvol` for reservoirs) | Input ([pod_frac](../../../introduction-1/water-allocation/place_of_use.wro/pod_frac.md), [pod_const_min](../../../introduction-1/water-allocation/place_of_use.wro/pod_const_min.md)) |
| Ordinary receiving-point type and fraction | `por_typ`, `por_frac` | Input ([por_typ](../../../introduction-1/water-allocation/place_of_use.wro/por_typ.md), [por_frac](../../../introduction-1/water-allocation/place_of_use.wro/por_frac.md)) |
| Canal conveyance and pipe loss fraction | Canal balance parameters; `loss_fr` (transfer routine uncalled) | Input ([water_canal.wal](../../../introduction-1/water-allocation/water_canal.wal/README.md), [loss_fr](../../../introduction-1/water-allocation/water_pipe.wal/loss_fr.md)) |
| Ordinary object connectivity fractions | Outgoing connection `frac` and hydrograph type | Input ([connectivity](../../../introduction-1/connectivity/README.md), [frac](../../../introduction-1/connectivity/hru.con/frac.md)) |

### Changes from SWAT 2009

* SWAT 2009 used a watershed configuration transfer command (.fig) to move a source fraction, a volume above a retained floor, or a fixed daily volume between reaches and reservoirs.
* SWAT 2009 also represented monthly consumptive withdrawals from ponds, reaches, and aquifers in .wus and from reservoirs in .res (section 6:2.5, Table 6:2-4, p. 379).
* SWAT+ replaces those commands with separate place-of-use and point-of-diversion allocation files, alongside fractional outflow connections for ordinary routing.
* Legacy SWAT 2009 transfer variables from Table 6:2-3 (Neitsch et al., 2011, p. 378) are preserved below for reference:

| Variable Name | Definition | Input File |
| --- | --- | --- |
| DEP_TYPE | Water source type | .fig |
| DEP_NUM | Water source location | .fig |
| DEST_TYPE | Destination type | .fig |
| DEST_NUM | Destination location | .fig |
| TRANS_AMT | Amount of water transferred | .fig |
| TRANS_CODE | Rule code governing water transfer | .fig |

### Related literature

* Neitsch et al. (2011), Sections 6:2.4 and 6:2.5, Tables 6:2-3 and 6:2-4, pp. 378–379, describes the legacy transfer and consumptive-use rules in prose without numbered equations. Included in the [theory references](../../references.md). [SWAT 2009 Theoretical Documentation, pp. 378–379](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=405).
* Bieger et al. (2017), *J. Am. Water Resour. Assoc.* 53(1):115–130, describes spatial objects, flow connections, and managed flow systems in SWAT+ (included in the [theory references](../../references.md)). [Introduction to SWAT+](https://doi.org/10.1111/1752-1688.12482).
