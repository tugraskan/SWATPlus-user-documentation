# Variable Storage Routing Method

The variable storage routing method (Williams, 1969) solves the reach continuity equation by expressing outflow over a routing time step as a storage-coefficient fraction of available water, where the storage coefficient adjusts dynamically with reach travel time.

Given travel time $TT$ ($\text{hr}$) and routing time step $\Delta t$ ($\text{hr}$), the dimensionless storage coefficient $SC$ is:

$$SC = \frac{2 \, \Delta t}{2 \, TT + \Delta t}$$

where $SC$ is the variable storage coefficient (dimensionless), $\Delta t$ is the routing time step ($\text{hr}$), and $TT$ is reach travel time at the current storage state ($\text{hr}$).

In classical kinematic storage routing, outflow volume during the time step is proportional to the sum of inflow and beginning reach storage, bounded by conservation of mass ($0 \le SC \le 1$):

$$V_{\text{out}} = SC \, V_{\text{tot}}$$

where $V_{\text{out}}$ is routed outflow volume during the time step ($\text{m}^3$), $SC$ is the storage coefficient (capped at $1$), and $V_{\text{tot}}$ is total water volume available in the reach ($\text{m}^3$).

Because $TT$ decreases as flow depth and velocity increase, larger floods produce larger storage coefficients $SC$ and shorter residence times within the reach.

### Source Code Implementation

In SWAT+ (`43ce5456`), Variable Storage routing (`bsn_cc%rte == 0`) executes inside [`ch_rtmusk.f90#L148-L162`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L148-L162) rather than standalone `ch_rtday.f90` (which is uncalled). During initialization ([`sd_hydsed_init.f90#L166-L168`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L166-L168)), when `bsn_cc%rte == 0` and daily routing is active (`time%step <= 1`), `substeps` is forced to `1` so the entire day is routed in a single step (`dthr = 24. / substeps`).

Note an important overwrite in [`ch_rtmusk.f90#L152-L155`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L152-L155): line 152 computes `dthr / (in2%ttime + out1%ttime + dthr)`, and line 153 immediately **overwrites** it with `bsn_prm%scoef * 2. * dthr / (2. * out1%ttime + dthr)` (`bsn_prm%scoef` defaults to `1.0` unless adjusted in `parameters.bsn`), clamping `scoef` to `1.` and computing `outflo = scoef * tot_stor%flo` directly from total storage (combined inflow + initial channel/floodplain storage) rather than `(in2 + out1)`.

```fortran
            sd_ch(jrch)%out1_vol = outflo
          else

            !! Variable Storage Coefficient method - sc=2*dt/(2*ttime+dt) - ttime=(in2+out1)/2
            scoef = dthr / (ch_rcurv(jrch)%in2%ttime + ch_rcurv(jrch)%out1%ttime + dthr)
            scoef = bsn_prm%scoef * 2. * dthr / (2.* ch_rcurv(jrch)%out1%ttime + dthr)
            scoef = Min (scoef, 1.)
            outflo = scoef * tot_stor(jrch)%flo
          end if
          
          !! compute outflow rating curve for next time step
          outflo_rate = outflo / dts      !convert to cms
          call rcurv_interp_flo (jrch, outflo_rate)
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`rte_cha`](../../../introduction-1/basin-1/codes.bsn/rte_cha.md) | Set to `0` to activate the Variable Storage branch in `ch_rtmusk` |
| [`scoef`](../../../introduction-1/basin-1/parameters.bsn/scoef.md) | Multiplies `2*dthr / (2*ttime + dthr)` on line 153 of `ch_rtmusk` before capping at `1.0` |
| [`len`](../../../introduction-1/channels/hyd-sed-lte.cha/len.md) | Reach length $L$ determining travel time $TT$ on the rating curve |
| [`slp`](../../../introduction-1/channels/hyd-sed-lte.cha/slp.md) | Slope $S_{\text{ch}}$ governing Manning velocity and $TT$ |
| [`mann`](../../../introduction-1/channels/hyd-sed-lte.cha/mann.md) | Roughness $n$ governing Manning velocity and $TT$ |
| [`wd`](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md) | Top bankfull width defining stage-storage volume and hydraulic radius |
| [`dp`](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md) | Bankfull depth defining rating-curve stages |
| [`side_slp`](../../../introduction-1/channels/hyd-sed-lte.cha/side_slp.md) | Channel side slope used to construct the rating curve |
