# Outflow

A reservoir alters the timing and magnitude of downstream flow. A spillway releases water as water level rises, while an operating rule can hold water back or release it to meet downstream demand. Where discharge observations exist, they can prescribe the intended release.

Daily inflow and direct rain can supply the requested release along with carried storage, after accounting for any separate withdrawals. When there is insufficient water, the reservoir releases only what is available. Evaporation and seepage losses are deducted after release.

- [Average Annual Release Rate for Uncontrolled Reservoir](average-annual-release-rate-for-uncontrolled-reservoir.md) describes drawdown, spillways, fixed and inflow-based rules, and natural lakes.
- [Measured Daily Outflow](measured-daily-outflow.md) describes how prescribed flows enter the water balance.
- [Target Release for Controlled Reservoir](target-release-for-controlled-reservoir.md) describes storage targets, irrigation and hydropower rules, and smoothing.

### Source Code Implementation

For `rel_tbl == "d"`, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L127-L145) evaluates `conditions` and calls [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L75-L103) to accumulate requested release into `ht2%flo`:

```fortran
        idat = res_ob(jres)%props
        if(res_ob(jres)%rel_tbl == "d") then
          !! determine reservoir outflow
          irel = res_dat(idat)%release
          d_tbl => dtbl_res(irel)
          pvol_m3 = res_ob(jres)%pvol
          evol_m3 = res_ob(jres)%evol
          if (res_wat_d(jres)%area_ha > 1.e-6) then
            dep = wbody%flo / res_wat_d(jres)%area_ha / 10000.     !m = m3 / ha / 10000m2/ha
          else
            dep = 0.
          end if
          weir_hgt = res_ob(jres)%weir_hgt
          call conditions (jres, irel)

                  !! Retrospective information -> Inflow and irrigation demand memory of the reservoir

          call res_hydro (jres, irel, pvol_m3, evol_m3)
          
```

After smoothing `ht2%flo` ([`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L146-L160)), [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L161-L166) calls [`res_sediment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L17-L63) on the decision-table path, or branches to [`res_rel_conds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_rel_conds.f90#L23-L70) for `ctbl_` tables (assigned in [`res_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read.f90#L119-L137)):

```fortran
          call res_sediment
        else
          ictbl = res_dat(idat)%release                              !! Osvaldo
          call res_rel_conds (ictbl, res(jres)%flo, ht1%flo, 0.)
          
        endif
```

The `ctbl_` branch bypasses outflow lag smoothing and `res_sediment`, and returns after setting a separate `release` variable when no top-level condition matches (leaving `ht2%flo` at zero from [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L39-L41)). Before the reservoir becomes operational, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L46) and [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L259-L263) forward incoming flow downstream; once operational, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L177-L185) caps outflow at storage plus direct precipitation.

| Input | How SWAT+ uses it |
| --- | --- |
| [`rel`](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) | Selects either a `res_rel.dtl` decision table (`"d"`) or `res_conds.dat` condition table |
| [`res_rel.dtl`](../../../../../introduction-1/decision-tables/res_rel.dtl/README.md) | Conditional actions executed by `conditions` and `res_hydro` |
| [`res_conds.dat`](../../../../../introduction-1/reservoirs/res_conds.dat/README.md) | Legacy module condition table executed by `res_rel_conds` (skips `res_sediment`) |
| [`yr_op`](../../../../../introduction-1/reservoirs/hydrology.res/yr_op.md) | Four-digit operational start year (`iyres`) before which inflow bypasses storage |
| [`mon_op`](../../../../../introduction-1/reservoirs/hydrology.res/mon_op.md) | Operational start month (`mores`) paired with `yr_op` |
| [`shp_co1`](../../../../../introduction-1/reservoirs/hydrology.res/shp_co1.md) | Rising-outflow exponential smoothing constant `lag_up` |
| [`shp_co2`](../../../../../introduction-1/reservoirs/hydrology.res/sho_co2.md) | Receding-outflow exponential smoothing constant `lag_down` |

### Changes from SWAT 2009

SWAT 2009 used fixed `IRESCO` choices for prescribed monthly or daily release, target release, and average annual release. In SWAT+, a `res_rel.dtl` table selects and can combine actions as operating conditions change. The alternative `res_conds.dat` table selects a tabular release.
