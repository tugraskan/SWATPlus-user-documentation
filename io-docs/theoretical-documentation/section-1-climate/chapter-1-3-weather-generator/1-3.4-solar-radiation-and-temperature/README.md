# 1:3.4 Solar Radiation & Temperature

The procedure used to generate daily values for maximum temperature, minimum temperature, and solar radiation (Richardson, 1981; Richardson and Wright, 1984) is based on the weakly stationary generating process presented by Matalas (1967). Daily serial and cross-correlated residuals ([1:3.4.1 Daily Residuals](1-3.4.1-daily-residuals.md)) are scaled by monthly standard deviations and added to wet- or dry-day adjusted monthly means ([1:3.4.2 Generated Values](1-3.4.2-generated-values.md) and [1:3.4.3 Adjustment for Clear/Overcast Conditions](1-3.4.3-adjustment-for-clear-overcast-conditions/README.md)). See **Source Code Implementation** below for SWAT+ subroutine calls and current solar-radiation behavior.

## Source Code Implementation

In [`climate_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L61-L113), SWAT+ calls [`cli_weatgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_weatgn.f90#L65-L100) once per weather station (and a second time on missing measured temperature days before calling `cli_tgen`), then evaluates temperature (`cli_tgen`) and solar radiation (`cli_clgen` and `cli_slrgen`).

**Suspected source defect in `43ce5456` (logged in `MODEL_ISSUES.md`, not intended solar-radiation behavior):** [`cli_slrgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_slrgen.f90#L30-L36) currently overwrites the generated daily radiation estimate with the unadjusted monthly mean `solarav(time%mo)`.

### Related literature

* **Inherited from SWAT 2009:** Richardson (1981), Richardson and Wright (1984), and Matalas (1967), cited in [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf).
