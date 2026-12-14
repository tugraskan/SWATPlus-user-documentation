# Chapter 1:2 Atmospheric Water

Precipitation is the mechanism by which water enters the land phase of the hydrologic cycle. Because precipitation controls the water balance, it is critical that the amount and distribution of precipitation in space and time are accurately represented by the model.

SWAT+ prepares daily or sub-daily precipitation, relative humidity, daily dew point, and the daily maximum half-hour rainfall fraction at the weather-station level, while snow accumulation and melt are evaluated per HRU. This chapter covers:

* [1:2.1 Precipitation](1-2.1-precipitation.md)
* [1:2.2 Maximum Half-Hour Rainfall](1-2.2-maximum-half-hour-rainfall.md)
* [1:2.3 Water Vapor](1-2.3-water-vapor.md)
* [1:2.4 Snow Cover](1-2.4-snow-cover.md)
* [1:2.5 Snow Melt](1-2.5-snow-melt/README.md)
* [1:2.6 Sub-daily and Missing Weather Data](1-2.6-sub-daily-precipitation-inputs.md)

### Source Code Implementation

Station precipitation is prepared one day ahead. Before the daily loop begins, the first value is loaded:

[`time_control.f90#L102`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L102)

```fortran
      call cli_precip_control (0)
```

Each simulation day, weather preparation starts by advancing that buffer:

[`climate_control.f90#L58-L59`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L58-L59)

```fortran
      !! Precipitation:
      call cli_precip_control (1)
```

The same daily routine then prepares temperature, solar radiation, relative humidity, and dew point ([`climate_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L61-L139)) and the maximum half-hour rainfall fraction ([`climate_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L237-L244)). Snow accumulation and melt are evaluated separately for each HRU ([`sq_snom.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_snom.f90#L51-L88)). Each subchapter documents its own calculations.
