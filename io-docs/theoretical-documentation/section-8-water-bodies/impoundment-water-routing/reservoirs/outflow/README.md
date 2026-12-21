# Outflow

A reservoir alters the timing and magnitude of downstream flow. A spillway releases water as water level rises, while an operating rule can hold water back or release it to meet downstream demand. Where discharge observations exist, they can prescribe the intended release.

Daily inflow and direct rain can supply the requested release along with carried storage, after accounting for any separate withdrawals. When there is insufficient water, the reservoir releases only what is available. Evaporation and seepage losses are deducted after release.

- [Measured Daily Outflow](measured-daily-outflow.md) describes how prescribed flows enter the water balance.
- [Fixed-Rate and Inflow-Based Releases](average-annual-release-rate-for-uncontrolled-reservoir.md) describes constant-rate, percentage, and inflow-based release actions.
- [Drawdown and Emergency Spill Releases](drawdown-and-emergency-spill.md) describes drawdown-day, combined drawdown-and-rate, and emergency spill actions.
- [Broad-Crested Weir Outflow](broad-crested-weir.md) describes head-based weir discharge over daily hourly steps.
- [Natural Lake Release](natural-lake-release.md) describes the power-law natural lake outflow formulation.
- [Target Release for Controlled Reservoir](target-release-for-controlled-reservoir.md) describes the inflow-augmented storage target rule.
- [Hanasaki Irrigation and Non-Irrigation Rules](hanasaki-irrigation-and-non-irrigation-rules.md) describes the rolling-memory irrigation and non-irrigation release rules.
- [Seasonal Hydropower Release](seasonal-hydropower-release.md) describes the seasonal and storage-limited turbine release rule.
- [Rising and Receding Outflow Lag](outflow-smoothing-lag.md) describes exponential smoothing of rising and receding release requests.

### Source Code Implementation

For [`rel`](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) selecting a [`res_rel.dtl`](../../../../../introduction-1/decision-tables/res_rel.dtl/README.md) decision table (`rel_tbl == "d"`), [`res_control.f90#L128-L160`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L128-L160) evaluates `conditions`, calls [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L75-L103) to accumulate requested release into `ht2%flo`, and applies exponential outflow lag smoothing, before [`res_control.f90#L161-L166`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L161-L166) calls [`res_sediment.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L17-L63) or branches to [`res_rel_conds.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_rel_conds.f90#L23-L70) for `ctbl_` [`res_conds.dat`](../../../../../introduction-1/reservoirs/res_conds.dat/README.md) tables (assigned in [`res_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read.f90#L119-L137)):

```fortran
          call res_sediment
        else
          ictbl = res_dat(idat)%release                              !! Osvaldo
          call res_rel_conds (ictbl, res(jres)%flo, ht1%flo, 0.)

        endif
```

The `ctbl_` branch bypasses outflow lag smoothing and `res_sediment`, and returns after setting a separate `release` variable when no top-level condition matches (leaving `ht2%flo` at zero from [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L39-L41)). Before the reservoir becomes operational, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L46) and [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L259-L263) forward incoming flow downstream; once operational, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L177-L185) caps outflow at storage plus direct precipitation.

### Changes from SWAT 2009

SWAT 2009 used fixed `IRESCO` choices for prescribed monthly or daily release, target release, and average annual release. In SWAT+, a `res_rel.dtl` table selects and can combine actions as operating conditions change. The alternative `res_conds.dat` table selects a tabular release.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*, Texas Water Resources Institute, Technical Report No. 406, §8:1.1.5. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=547)
