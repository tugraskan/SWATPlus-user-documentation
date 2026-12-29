# Chapter 1:3 Weather Generator

SWAT+ requires daily values of precipitation, maximum and minimum air temperature, solar radiation, relative humidity, and wind speed. The user may read these inputs from station data files or generate them from monthly statistics summarized over a number of years.

SWAT+ includes the WXGEN weather generator (Sharpley and Williams, 1990), developed for the contiguous United States, to generate full synthetic weather series or to fill gaps in measured records. Daily values from another weather generator may also be formatted and read as input.

Whether it rains on a given day has a strong effect on that day's temperature, solar radiation, and relative humidity. The generator therefore produces precipitation first. Maximum temperature, solar radiation, and relative humidity are then adjusted according to whether the day is wet or dry. Wind speed is generated independently. For sub-daily simulations, the daily rainfall is also distributed over the day. The chapter covers:

* [1:3.1 Precipitation](1-3.1-precipitation/README.md): wet or dry day occurrence and daily rainfall amount.
* [1:3.2 Maximum Half-Hour Rainfall](1-3.2-maximum-half-hour-rainfall/README.md): the monthly and daily share of rain falling in the most intense half hour.
* [1:3.3 Distribution of Rainfall Within Day](1-3.3-distribution-of-rainfall-within-day/README.md): storm intensity through the day.
* [1:3.4 Solar Radiation & Temperature](1-3.4-solar-radiation-and-temperature/README.md): related daily variations and wet or dry day adjustments.
* [1:3.5 Relative Humidity](1-3.5-relative-humidity/README.md): monthly mean humidity and daily values.
* [1:3.6 Wind Speed](1-3.6-wind-speed.md): generated daily wind speed.
* [1:3.6a Measured Wind Speed and Height](1-3.6a-measured-wind-speed.md): adjusting wind speed for measurement height.

### Model Implementation

Monthly statistics for each generator station are supplied in [weather-wgn.cli](../../../introduction-1/climate/weather-wgn.cli/README.md). [weather-sta.cli](../../../introduction-1/climate/weather-sta.cli/README.md) assigns a generator station to each weather station and states, for each variable, whether it is read from a measured record or simulated. In measured records, values of -99 and dates outside the record are generated; see [1:2.6 Sub-daily and Missing Weather Data](../chapter-1-2-atmospheric-water/1-2.6-sub-daily-precipitation-inputs.md) for the precipitation exceptions.

The generator statistics are prepared once at the start of the run. Each simulation day, SWAT+ then prepares precipitation (one day ahead), temperature, solar radiation, relative humidity, wind speed, and the maximum half-hour rainfall fraction.

Every generator station starts from the same random-number seeds, so stations that are simulated in the same way draw the same random numbers, and their daily values are closely related. The [igen](../../../introduction-1/basin-1/parameters.bsn/igen.md) setting in parameters.bsn changes the random number sequences.

Three behaviors appear to be defects:

* The wet or dry status used to generate a day's rain comes from two days earlier, not the previous day.
* Generated solar radiation equals the monthly average every day, so the wet-day and random adjustments have no effect.
* In sub-daily runs, a station with simulated precipitation receives no rain.

### Changes from SWAT 2009

* Generator statistics belong to generator stations that are assigned to weather stations, instead of to subbasins.
* Daily rainfall amounts use the skewed distribution only; the exponential option was removed.
* The maximum half-hour rainfall fraction is always generated from monthly statistics, including when sub-daily rainfall is measured.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 1, Chapter 3 (Weather Generator), pp. 65–88. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=87)
* Sharpley, A. N., and J. R. Williams, eds. (1990). *EPIC-Erosion Productivity Impact Calculator, 1. Model Documentation*. U.S. Department of Agriculture, Agricultural Research Service, Technical Bulletin 1768.
