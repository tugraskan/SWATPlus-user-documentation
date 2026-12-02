# 1:3.4.3 Adjustment for Clear/Overcast Conditions

Maximum temperature and solar radiation are lower on overcast/wet days than on clear/dry days. To represent the influence of precipitation occurrence on generated values, the monthly mean daily maximum temperature $\mu mx_{mon}$ and monthly mean solar radiation $\mu rad_{mon}$ ([1:3.4.2 Generated Values](../1-3.4.2-generated-values.md)) are adjusted for wet or dry conditions ([1:3.4.3.1 Maximum Temperature](1-3.4.3.1-maximum-temperature.md) and [1:3.4.3.2 Solar Radiation](1-3.4.3.2-solar-radiation.md)). See **Source Code Implementation** below for how SWAT+ evaluates these adjustments.

## Source Code Implementation

In SWAT+ (`43ce5456`), [`cli_tgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_tgen.f90#L42-L45) retains the wet/dry adjustment for generated maximum air temperature.

**Suspected source defect in `43ce5456` (logged in `MODEL_ISSUES.md`, not intended solar-radiation behavior):** [`cli_slrgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_slrgen.f90#L30-L36) computes the wet/dry solar radiation adjustment and then unconditionally overwrites `wst(iwst)%weat%solrad` with the unadjusted monthly mean `wgn(iwgn)%solarav(time%mo)`.
