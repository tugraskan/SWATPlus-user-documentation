# 2:4.2 Aquifer Water Balance

An aquifer object tracks groundwater storage as an equivalent water depth over its surface area. Each day, incoming recharge increases storage while pumping withdrawals, baseflow discharge, deeper seepage, and revap remove water from storage:

$$S_t = S_{t-1} + R_t - W_t - Q_t - L_t - E_t \qquad \text{2:4.2.1}$$

where:

* $S_t$ is water stored in the aquifer at the end of day $t$ (mm H2O),
* $S_{t-1}$ is water stored in the aquifer at the end of day $t - 1$ (mm H2O),
* $R_t$ is daily recharge entering the aquifer on day $t$ (mm H2O),
* $W_t$ is groundwater removed by pumping or water allocation on day $t$ (mm H2O),
* $Q_t$ is groundwater baseflow discharged on day $t$ (mm H2O),
* $L_t$ is seepage leaving the aquifer on day $t$ (mm H2O), and
* $E_t$ is revap loss from the aquifer on day $t$ (mm H2O).

* [Recharge](2-4.2.1-recharge.md)
* [Seepage and deeper recharge](2-4.2.2-partitioning-of-recharge-between-shallow-and-deep-aquifer.md)
* [Baseflow](2-4.2.3-groundwater-base-flow.md)
* [Revap](2-4.2.4-revap.md)
* [Pumping](2-4.2.5-pumping.md)
* [Water-table depth](2-4.2.6-groundwater-height.md)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily aquifer water balance | 2:4.2.1 ($S_t = S_{t-1} + R_t - W_t - Q_t - L_t - E_t$) | **Sequential daily update in `aqu_1d_control`** (`rchrg` directly to `stor` with vadose delay commented out, then `wallo_control`, `dep_wt`, `flo`, `seep`, and `revap`) |

#### Daily sequence in `aqu_1d_control`

In [`aqu_1d_control.f90#L63-L74`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L63-L74), each daily step begins by setting object, database, and weather-station pointers, recording initial storage `stor_init`, and clearing the outgoing baseflow (`hd(1)`) and deep-seepage (`hd(2)`) hydrographs.

[`aqu_1d_control.f90#L63-L74`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L63-L74):

```fortran
      !! set pointers to aquifer database and weather station
      iaq = ob(icmd)%num
      iaqdb = ob(icmd)%props
      iwst = ob(icmd)%wst
      stor_init = aqu_d(iaq)%stor

      ob(icmd)%hd(1) = hz
      ob(icmd)%hd(2) = hz
      if (cs_db%num_tot > 0) then
        obcs(icmd)%hd(1) = hin_csz
        obcs(icmd)%hd(2) = hin_csz
      end if
```

From there, [`aqu_1d_control.f90#L77-L136`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L77-L136) updates `aqu_d(iaq)%stor` sequentially across each flux component (see the linked pages for each routine's code):
1. Converts incoming volume `ob(icmd)%hin%flo` to depth `rchrg` in mm without applying the commented-out vadose delay (`#L93`) and adds `rchrg` to `stor` ([Recharge](2-4.2.1-recharge.md)).
2. Calls `wallo_control(aqu_prm(iaq)%wallo_pod)` when `wallo_pod > 0` to apply pumping withdrawals ([Pumping](2-4.2.5-pumping.md)).
3. Recomputes water-table depth `dep_wt` from updated storage ([Water-table depth](2-4.2.6-groundwater-height.md)).
4. Evaluates baseflow `flo` when `dep_wt <= flo_min`, deducts it from `stor`, and sets `ob(icmd)%hd(1)%flo` ([Baseflow](2-4.2.3-groundwater-base-flow.md)).
5. Computes deep seepage `seep` from `rchrg` capped by remaining `stor`, exports it to `ob(icmd)%hd(2)%flo`, and deducts it from `stor` ([Seepage and deeper recharge](2-4.2.2-partitioning-of-recharge-between-shallow-and-deep-aquifer.md)).
6. Evaluates `revap` when `dep_wt < revap_min` capped by remaining `stor` and deducts it from `stor` ([Revap](2-4.2.4-revap.md)).
7. Accumulates daily total inflows and outflows (`hin_tot` and `hout_tot = hd(1) + hd(2)`) at [`aqu_1d_control.f90#L403-L404`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L403-L404).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Aquifer storage $S_t, S_{t-1}$ | `aqu_d(iaq)%stor` after/before step | Initialized from [`dep_bot`](../../../../introduction-1/aquifers/aquifer.aqu/dep_bot.md), [`dep_wt`](../../../../introduction-1/aquifers/aquifer.aqu/dep_wt-1.md), [`spec_yld`](../../../../introduction-1/aquifers/aquifer.aqu/spec_yld.md) in `aqu_initial` (mm) |
| Daily recharge $R_t$ | `aqu_d(iaq)%rchrg` | Incoming `ob(icmd)%hin%flo / (10. * area_ha)` in `aqu_1d_control`; see [Recharge](2-4.2.1-recharge.md) (mm) |
| Pumping withdrawal $W_t$ | `wallo_control` deduction on `stor` | When [`point_of_diver.wro`](../../../../introduction-1/water-allocation/point_of_diver.wro/README.md) sets `wallo_pod > 0`; see [Pumping](2-4.2.5-pumping.md) (mm) |
| Baseflow discharge $Q_t$ | `aqu_d(iaq)%flo` (`ob%hd(1)%flo`) | Uses [`gw_flo`](../../../../introduction-1/aquifers/aquifer.aqu/gw_flo.md), [`alpha_bf`](../../../../introduction-1/aquifers/aquifer.aqu/alpha_bf.md), [`flo_min`](../../../../introduction-1/aquifers/aquifer.aqu/flo_min.md), [`bf_max`](../../../../introduction-1/aquifers/aquifer.aqu/flo_max.md); see [Baseflow](2-4.2.3-groundwater-base-flow.md) (mm) |
| Deep seepage loss $L_t$ | `aqu_d(iaq)%seep` (`ob%hd(2)%flo`) | Fraction [`rchg_dp`](../../../../introduction-1/aquifers/aquifer.aqu/rchg_dp.md) of `rchrg`; see [Seepage and deeper recharge](2-4.2.2-partitioning-of-recharge-between-shallow-and-deep-aquifer.md) (mm) |
| Revap loss $E_t$ | `aqu_d(iaq)%revap` | Uses [`revap`](../../../../introduction-1/aquifers/aquifer.aqu/revap.md) and [`revap_min`](../../../../introduction-1/aquifers/aquifer.aqu/revap_min.md); see [Revap](2-4.2.4-revap.md) (mm) |

### Changes from SWAT 2009

* TR-406 formulated equation 2:4.2.1 for a fixed subbasin shallow aquifer without a separate seepage deduction term because SWAT 2009 subtracted deep-aquifer percolation from recharge upfront.
* SWAT+ applies equation 2:4.2.1 uniformly to every modular `aqu` object, adding total incoming recharge `rchrg` to `stor` first and deducting deeper seepage `seep` sequentially after pumping and baseflow in [`aqu_1d_control.f90#L123-L127`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L123-L127).

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:4.2, Eq. 2:4.2.1, p. 171. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=194)
