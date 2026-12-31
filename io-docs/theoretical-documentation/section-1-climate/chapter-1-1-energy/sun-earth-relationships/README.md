# 1:1.1 Sun-Earth Relationships

Solar radiation calculations depend on the position of the Earth relative to the Sun and on where a location sits on the Earth's surface. The Earth–Sun distance and solar declination change through the year. Together with latitude, they control the length of the day and the amount of radiation reaching the location. Daylength also affects plant dormancy. This section gives the underlying solar relationships:

* [1:1.1.1 Distance between Earth and Sun](distance-between-earth-and-sun.md)
* [1:1.1.2 Solar Declination](solar-declination.md)
* [1:1.1.3 Solar Noon, Sunrise, Sunset, and Daylength](solar-noon-sunrise-sunset-and-daylength.md)

### Model Implementation

At the start of each simulation day, SWAT+ uses the day of the year, which follows from the simulation dates in [time.sim](../../../../introduction-1/simulation-settings/time.sim/README.md), to find the Earth–Sun distance factor and solar declination. For each weather station, listed in [weather-sta.cli](../../../../introduction-1/climate/weather-sta.cli/README.md), it combines these with the [latitude](../../../../introduction-1/climate/weather-wgn.cli/latitude.md) of the assigned generator station in [weather-wgn.cli](../../../../introduction-1/climate/weather-wgn.cli/README.md) to get daylength and maximum possible solar radiation. Daylength also helps decide when plants enter and leave dormancy, using a threshold that can be set with [dorm_hr in parameters.bsn](../../../../introduction-1/basin-1/parameters.bsn/dorm_hr.md). Solar noon, sunrise time, and sunset time are not calculated as separate values.

### Changes from SWAT 2009

* Latitude comes from the weather generator station instead of the subbasin.
* Relative to the SWAT 2009 documentation, the separate sunrise and sunset time equations are replaced by one hour angle for both.
* The Earth–Sun distance and solar declination equations are unchanged.

### Related literature

* Iqbal, M. (1983). *An Introduction to Solar Radiation*. Academic Press, New York.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. §1:1.1, pp. 30–32. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=52)
