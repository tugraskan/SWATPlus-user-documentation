# Outflow

Reservoir outflow governs downstream flood attenuation, environmental baseflows, and water-supply releases. SWAT+ supports uncontrolled spillway/drawdown equations, prescribed gauge time series, target-storage and Hanasaki-style operational rules, and legacy condition tables, along with optional exponential smoothing to damp abrupt threshold transitions.

Topics covered in this section:
- [Average Annual Release Rate for Uncontrolled Reservoir](average-annual-release-rate-for-uncontrolled-reservoir.md) — drawdown days, fixed rates, weir discharge, and natural lake outflow.
- [Measured Daily Outflow](measured-daily-outflow.md) — prescribed daily, monthly, and annual release records.
- [Target Release for Controlled Reservoir](target-release-for-controlled-reservoir.md) — target-volume rules, Hanasaki irrigation/non-irrigation rules, hydropower, and exponential lag smoothing.

### Source Code Implementation

In [`res_control.f90#L130-L166`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L130-L166), reservoirs configured with a decision table (`res_ob(jres)%rel_tbl == "d"`) evaluate condition rules via `conditions` and compute release `ht2%flo` in [`res_hydro.f90#L103-L353`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L103-L353), apply rising/receding exponential lag smoothing (`lag_up`, `lag_down`), and invoke [`res_sediment.f90#L1-L64`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L1-L64). Reservoirs pointing to a legacy condition table (`else` branch, `res_conds.dat`) call [`res_rel_conds.f90#L1-L72`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_rel_conds.f90#L1-L72) and skip `res_sediment` (`MODEL_ISSUES.md`). Prior to operational date (`iyres`, `mores`), [`res_control.f90#L43-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L44) passes incoming flow unchanged ([`res_control.f90#L261`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L261)).

| Input | How SWAT+ uses it |
| --- | --- |
| [`rel`](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) | Selects either a `res_rel.dtl` decision table (`"d"`) or `res_conds.dat` condition table |
| [`res_rel.dtl`](../../../../../introduction-1/decision-tables/res_rel.dtl/README.md) | Conditional actions executed by `conditions` and `res_hydro` |
| [`res_conds.dat`](../../../../../introduction-1/reservoirs/res_conds.dat/README.md) | Legacy module condition table executed by `res_rel_conds` (skips `res_sediment`) |
| [`yr_op`](../../../../../introduction-1/reservoirs/hydrology.res/yr_op.md) | Four-digit operational start year (`iyres`) before which inflow bypasses storage |
| [`mon_op`](../../../../../introduction-1/reservoirs/hydrology.res/mon_op.md) | Operational start month (`mores`) paired with `yr_op` |
| [`shp_co1`](../../../../../introduction-1/reservoirs/hydrology.res/shp_co1.md) | Rising-outflow exponential smoothing constant `lag_up` |
| [`sho_co2`](../../../../../introduction-1/reservoirs/hydrology.res/sho_co2.md) | Receding-outflow exponential smoothing constant `lag_down` |
