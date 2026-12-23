# 1:3.5 Relative Humidity

Relative humidity is required by SWAT+ when the Penman–Monteith or Priestley–Taylor equation is used to estimate potential evapotranspiration, and is also used to compute vapor pressure deficit in plant growth and atmospheric radiation in stream temperature modeling. Daily average relative humidity values are generated from a triangular distribution using monthly mean relative humidity (Williams, for EPIC; Sharpley and Williams, 1990), as detailed in [1:3.5.1 Mean Monthly Relative Humidity](1-3.5.1-mean-monthly-relative-humidity.md), [1:3.5.2 Generated Daily Value](1-3.5.2-generated-daily-value.md), and [1:3.5.3 Adjustment for Clear/Overcast Conditions](1-3.5.3-adjustment-for-clear-overcast-conditions.md). See **Source Code Implementation** below for SWAT+ initialization and routine details.

### Source Code Implementation

SWAT+ calls the humidity generator for a weather station when its [hmd](../../../../introduction-1/climate/weather-sta.cli/hmd.md) entry in `weather-sta.cli` is `sim`:

[`climate_control.f90#L116-L120`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L116-L120)

```fortran
      do iwst = 1, db_mx%wst
        iwgn = wst(iwst)%wco%wgn
        if (wst(iwst)%wco_c%hgage == "sim") then
          call cli_rhgen(iwgn)
        else
```

Stations with measured records also use the generator for missing days; see [1:3.5.2 Generated Daily Value](1-3.5.2-generated-daily-value.md). The monthly humidity input can be given as relative humidity or dew-point temperature; see [1:3.5.1 Mean Monthly Relative Humidity](1-3.5.1-mean-monthly-relative-humidity.md).

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §1:3.5 (citing Sharpley and Williams, 1990). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
