# 2:4.2 Aquifer Water Balance

An aquifer object tracks groundwater storage as an equivalent water depth over its surface area. Each day, incoming recharge increases storage while pumping withdrawals, baseflow discharge, deeper seepage, and revap remove water from storage:

$$S_t = S_{t-1} + R_t - W_t - Q_t - L_t - E_t \qquad \text{2:4.2.1}$$

where:
- $S_t$ is water stored in the aquifer at the end of day $t$ (mm H2O),
- $S_{t-1}$ is water stored in the aquifer at the end of day $t - 1$ (mm H2O),
- $R_t$ is daily recharge entering the aquifer on day $t$ (mm H2O),
- $W_t$ is groundwater removed by pumping or water allocation on day $t$ (mm H2O),
- $Q_t$ is groundwater baseflow discharged on day $t$ (mm H2O),
- $L_t$ is seepage leaving the aquifer on day $t$ (mm H2O), and
- $E_t$ is revap loss from the aquifer on day $t$ (mm H2O).

* [Recharge](2-4.2.1-recharge.md)
* [Seepage and deeper recharge](2-4.2.2-partitioning-of-recharge-between-shallow-and-deep-aquifer.md)
* [Baseflow](2-4.2.3-groundwater-base-flow.md)
* [Revap](2-4.2.4-revap.md)
* [Pumping](2-4.2.5-pumping.md)
* [Water-table depth](2-4.2.6-groundwater-height.md)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily aquifer water balance | `2:4.2.1` ($S_t = S_{t-1} + R_t - W_t - Q_t - L_t - E_t$) | **Sequential daily update in `aqu_1d_control`** (`rchrg` directly to `stor` with vadose delay commented out, then `wallo_control`, `dep_wt`, `flo`, `seep`, and `revap`) |

#### Daily sequence in `aqu_1d_control`

In [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L77-L95), incoming volume `ob(icmd)%hin%flo` is converted to depth `rchrg` in mm without applying the commented-out vadose delay (`#L93`). [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L97-L136) then updates aquifer storage sequentially across recharge, pumping withdrawal, water-table depth, baseflow, seepage, and revap:

```fortran
      !! add recharge to aquifer storage
      aqu_d(iaq)%stor = aqu_d(iaq)%stor + aqu_d(iaq)%rchrg
      
      !! if channel is a POD, allocate water for users and adjust flow in channel accordingly
      if (aqu_prm(iaq)%wallo_pod > 0) then
        call wallo_control (aqu_prm(iaq)%wallo_pod)
      end if

      !! compute groundwater depth from surface
      aqu_d(iaq)%dep_wt = aqu_dat(iaq)%dep_bot - (aqu_d(iaq)%stor / (1000. * aqu_dat(iaq)%spyld))
      aqu_d(iaq)%dep_wt = max (0., aqu_d(iaq)%dep_wt)

      !! compute flow and substract from storage
      if (aqu_d(iaq)%dep_wt <= aqu_dat(iaq)%flo_min) then
        aqu_d(iaq)%flo = aqu_d(iaq)%flo * aqu_prm(iaq)%alpha_e + aqu_d(iaq)%rchrg * (1. - aqu_prm(iaq)%alpha_e)
        aqu_d(iaq)%flo = Max (0., aqu_d(iaq)%flo)
        aqu_d(iaq)%flo = Min (aqu_d(iaq)%stor, aqu_d(iaq)%flo)
        aqu_d(iaq)%stor = aqu_d(iaq)%stor - aqu_d(iaq)%flo
      else
        aqu_d(iaq)%flo = 0.
      endif

      !! set hydrograph flow from aquifer- convert mm to m3
      ob(icmd)%hd(1)%flo = 10. * aqu_d(iaq)%flo * ob(icmd)%area_ha
      
      !! compute seepage through aquifer and subtract from storage
      aqu_d(iaq)%seep = aqu_d(iaq)%rchrg * aqu_dat(iaq)%seep
      aqu_d(iaq)%seep = amin1 (aqu_d(iaq)%seep, aqu_d(iaq)%stor)
      ob(icmd)%hd(2)%flo = 10. * aqu_d(iaq)%seep * ob(icmd)%area_ha
      
      aqu_d(iaq)%stor = aqu_d(iaq)%stor - aqu_d(iaq)%seep
      
      !! compute revap (deep root uptake from aquifer) and subtract from storage
      if (aqu_d(iaq)%dep_wt < aqu_dat(iaq)%revap_min) then
        aqu_d(iaq)%revap = wst(iwst)%weat%pet * aqu_dat(iaq)%revap_co
        aqu_d(iaq)%revap = amin1 (aqu_d(iaq)%revap, aqu_d(iaq)%stor)
        aqu_d(iaq)%stor = aqu_d(iaq)%stor - aqu_d(iaq)%revap
      else
        aqu_d(iaq)%revap = 0.
      end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Aquifer storage $S_t, S_{t-1}$ | `aqu_d(iaq)%stor` after/before step | Initialized from [`dep_bot`](../../../../introduction-1/aquifers/aquifer.aqu/dep_bot.md), [`dep_wt`](../../../../introduction-1/aquifers/aquifer.aqu/dep_wt-1.md), [`spec_yld`](../../../../introduction-1/aquifers/aquifer.aqu/spec_yld.md) in `aqu_initial` (mm) |
| Daily recharge $R_t$ | `aqu_d(iaq)%rchrg` | Incoming `ob(icmd)%hin%flo / (10. * area_ha)` in `aqu_1d_control`; see [Recharge](2-4.2.1-recharge.md) (mm) |
| Pumping withdrawal $W_t$ | `wallo_control` deduction on `stor` | When [`point_of_diver.wro`](../../../../introduction-1/water-allocation/point_of_diver.wro/README.md) sets `wallo_pod > 0`; see [Pumping](2-4.2.5-pumping.md) (mm) |
| Baseflow discharge $Q_t$ | `aqu_d(iaq)%flo` (`ob%hd(1)%flo`) | Uses [`gw_flo`](../../../../introduction-1/aquifers/aquifer.aqu/gw_flo.md), [`alpha_bf`](../../../../introduction-1/aquifers/aquifer.aqu/alpha_bf.md), [`flo_min`](../../../../introduction-1/aquifers/aquifer.aqu/flo_min.md), [`bf_max`](../../../../introduction-1/aquifers/aquifer.aqu/flo_max.md); see [Baseflow](2-4.2.3-groundwater-base-flow.md) (mm) |
| Deep seepage loss $L_t$ | `aqu_d(iaq)%seep` (`ob%hd(2)%flo`) | Fraction [`rchg_dp`](../../../../introduction-1/aquifers/aquifer.aqu/rchg_dp.md) of `rchrg`; see [Seepage and deeper recharge](2-4.2.2-partitioning-of-recharge-between-shallow-and-deep-aquifer.md) (mm) |
| Revap loss $E_t$ | `aqu_d(iaq)%revap` | Uses [`revap`](../../../../introduction-1/aquifers/aquifer.aqu/revap.md) and [`revap_min`](../../../../introduction-1/aquifers/aquifer.aqu/revap_min.md); see [Revap](2-4.2.4-revap.md) (mm) |
