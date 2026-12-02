# Chapter 1:2 Atmospheric Water

Precipitation is the mechanism by which water enters the land phase of the hydrologic cycle. Because precipitation controls the water balance, it is critical that the amount and distribution of precipitation in space and time are accurately represented by the model.

SWAT+ prepares daily or sub-daily precipitation, relative humidity, daily dew point, and the daily maximum half-hour rainfall fraction at the weather-station level, while snow accumulation and melt are evaluated per HRU. This chapter covers:

* [1:2.1 Precipitation](1-2.1-precipitation.md)
* [1:2.2 Maximum Half-Hour Rainfall](1-2.2-maximum-half-hour-rainfall.md)
* [1:2.3 Water Vapor](1-2.3-water-vapor.md)
* [1:2.4 Snow Cover](1-2.4-snow-cover.md)
* [1:2.5 Snow Melt](1-2.5-snow-melt/README.md)
* [1:2.6 Sub-daily and Missing Weather Data](1-2.6-sub-daily-precipitation-inputs.md)

## Source Code Implementation

In SWAT+ (`43ce5456`), [`climate_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L58-L139) prepares daily or sub-daily precipitation (via [`cli_precip_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_precip_control.f90#L54-L124)), relative humidity, daily dew point, and the daily maximum half-hour rainfall fraction ([`climate_control.f90#L237-L244`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L237-L244)), while snow accumulation and melt are evaluated per HRU in [`sq_snom.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_snom.f90#L51-L88).
