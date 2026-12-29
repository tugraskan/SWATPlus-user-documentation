# 1:3.5 Relative Humidity

Relative humidity is the ratio of the actual vapor pressure of the air to the saturation vapor pressure at the same temperature. It describes how dry the air is, and so how strongly the air draws water from soil, water, and plant surfaces. SWAT+ uses it in the Penman-Monteith and Priestley-Taylor estimates of potential evapotranspiration, in the vapor pressure deficit that limits plant growth, and in the atmospheric long-wave radiation that warms stream water. Generated daily values are drawn from a triangular distribution based on the monthly mean relative humidity, a method developed by J.R. Williams for the EPIC model (Sharpley and Williams, 1990). This section covers:

* [1:3.5.1 Mean Monthly Relative Humidity](1-3.5.1-mean-monthly-relative-humidity.md)
* [1:3.5.2 Generated Daily Value](1-3.5.2-generated-daily-value.md)
* [1:3.5.3 Adjustment for Clear/Overcast Conditions](1-3.5.3-adjustment-for-clear-overcast-conditions.md)

### Model Implementation

Each day SWAT+ sets a relative humidity for every weather station. It is either generated or measured, as chosen in the [hmd](../../../../introduction-1/climate/weather-sta.cli/hmd.md) column of weather-sta.cli. Measured values, entered as fractions, come from the files listed in [hmd.cli](../../../../introduction-1/climate/hmd.cli-and-humidity-data-files.md). The generator fills measured days marked as missing (−99) and days outside the period of record. A day left out of a file is not treated as missing: it is read as zero and then raised to the 0.01 minimum, so every day in the record should be listed. The generator takes its monthly values from [dew_ave](../../../../introduction-1/climate/weather-wgn.cli/dew_ave.md) in weather-wgn.cli, which may hold relative humidity or dew point temperature.

In standard HRUs, humidity enters the Priestley-Taylor and Penman-Monteith methods, selected by [pet](../../../../introduction-1/basin-1/codes.bsn/pet.md) in codes.bsn. A high vapor pressure deficit also lowers radiation-use efficiency, whichever method is selected. Simplified HRUs do not use humidity. In channels, humidity is used in a heat exchange calculation, but the resulting temperature is not passed downstream, which appears to be a model defect (see [Water Temperature](../../chapter-1-1-energy/1-1.3-temperature/1-1.3.4-water-temperature.md)).

### Changes from SWAT 2009

* Measured or generated humidity is chosen separately for each weather station, rather than by one code for the whole watershed.
* Monthly humidity can be supplied as relative humidity fractions as well as dew point temperature.
* Channels have an added heat exchange calculation that uses humidity.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. §1:3.5, pp. 81–84. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=103)
* Sharpley, A.N., and J.R. Williams (eds.). (1990). EPIC-Erosion Productivity Impact Calculator, 1. Model documentation. U.S. Department of Agriculture, Agricultural Research Service, Technical Bulletin 1768.
