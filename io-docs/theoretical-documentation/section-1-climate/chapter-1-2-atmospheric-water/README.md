# Chapter 1:2 Atmospheric Water

Precipitation is the mechanism by which water enters the land phase of the hydrologic cycle. Because precipitation controls the water balance, it is critical that the amount and distribution of precipitation in space and time are accurately represented by the model.

The intensity of rainfall affects runoff peaks and erosion, the humidity of the air affects evaporative demand, and precipitation that falls as snow is stored until it melts. This chapter covers:

* [1:2.1 Precipitation](1-2.1-precipitation.md)
* [1:2.2 Maximum Half-Hour Rainfall](1-2.2-maximum-half-hour-rainfall.md)
* [1:2.3 Water Vapor](1-2.3-water-vapor.md)
* [1:2.4 Snow Cover](1-2.4-snow-cover.md)
* [1:2.5 Snow Melt](1-2.5-snow-melt/README.md)
* [1:2.6 Sub-daily and Missing Weather Data](1-2.6-sub-daily-precipitation-inputs.md)

### Model Implementation

At the start of each simulation day, SWAT+ prepares precipitation, relative humidity, dew point, and the maximum half-hour rainfall fraction for every weather station, as assigned in [weather-sta.cli](../../../introduction-1/climate/weather-sta.cli/README.md).

* Precipitation (daily or sub-daily) comes from measured records ([pcp.cli](../../../introduction-1/climate/pcp.cli-and-precipitation-data-files.md)) or the weather generator ([weather-wgn.cli](../../../introduction-1/climate/weather-wgn.cli/README.md)). It is prepared one day ahead, so management rules can check the next day's rain.
* Relative humidity comes from measured records ([hmd.cli](../../../introduction-1/climate/hmd.cli-and-humidity-data-files.md)) or the weather generator.
* Dew point is calculated from air temperature and humidity.
* The half-hour rainfall fraction is always generated.

Snow accumulation and melt are calculated for each hydrologic response unit (HRU), using the parameters in [snow.sno](../../../introduction-1/hydrology/snow.sno/README.md). Simplified HRUs use a fixed rule instead: precipitation is snow when mean air temperature is below 0 °C, and otherwise up to 4.57 mm of snow water melts per day for each degree above 0 °C.

### Changes from SWAT 2009

* Weather is prepared for each weather station instead of each subbasin.
* The maximum half-hour rainfall fraction is always generated from monthly statistics. SWAT 2009 calculated it from sub-daily rainfall records when those were used.
* A dew-point temperature was added for stream temperature. It stays within 0.2 °C of mean air temperature, which appears to be a model defect.
* Snow pack temperature no longer carries over from one day to the next, which appears to be a model defect.
* Simplified HRUs, with their own snow rule, were added.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 1, Chapter 2 (Atmospheric Water), pp. 51–62. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=73)
