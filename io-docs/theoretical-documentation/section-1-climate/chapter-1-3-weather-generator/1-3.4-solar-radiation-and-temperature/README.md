# 1:3.4 Solar Radiation & Temperature

The procedure used to generate daily values for maximum temperature, minimum temperature, and solar radiation (Richardson, 1981; Richardson and Wright, 1984) is based on the weakly stationary generating process presented by Matalas (1967). Daily serial and cross-correlated residuals ([1:3.4.1 Daily Residuals](1-3.4.1-daily-residuals.md)) are scaled by monthly standard deviations and added to wet- or dry-day adjusted monthly means ([1:3.4.2 Generated Values](1-3.4.2-generated-values.md) and [1:3.4.3 Adjustment for Clear/Overcast Conditions](1-3.4.3-adjustment-for-clear-overcast-conditions/README.md)). See **Source Code Implementation** below for the SWAT+ calling sequence and current solar-radiation behavior.

### Source Code Implementation

For each weather station, the daily temperature loop draws the residuals before any temperature is generated, using the weather generator assigned to that station:

[`climate_control.f90#L61-L64`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L61-L64)

```fortran
!! Temperature:
      do iwst = 1, db_mx%wst
        iwgn = wst(iwst)%wco%wgn
        call cli_weatgn(iwgn)
```

The residual calculation is shown on [1:3.4.1 Daily Residuals](1-3.4.1-daily-residuals.md). Temperature is then generated only when it is simulated or a measured value is missing. A missing measured value [draws the residuals a second time](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L81-L85) for that day before generating the temperature (see [1:3.4.2 Generated Values](1-3.4.2-generated-values.md)). Solar radiation is likewise generated only when it is simulated or missing.

From source reading, the current solar radiation routine replaces its generated daily value with the monthly mean, so generated radiation has no wet/dry adjustment or daily variation (see [1:3.4.3.2 Solar Radiation](1-3.4.3-adjustment-for-clear-overcast-conditions/1-3.4.3.2-solar-radiation.md)).

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §1:3.4 (citing Matalas, 1967; Richardson, 1981; Richardson and Wright, 1984). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
