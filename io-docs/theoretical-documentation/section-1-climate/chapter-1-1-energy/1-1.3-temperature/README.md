---
icon: temperature-full
---

# 1:1.3 Temperature

Temperature influences a number of physical, chemical, and biological processes. Plant production is strongly temperature dependent, as are organic matter decomposition and mineralization. This section covers the three temperatures that drive these processes, in the air, the soil, and the water:

* [1:1.3.1 Daily Air Temperature](1-1.3.1-daily-air-temperature.md)
* [1:1.3.3 Soil Temperature](1-1.3.3-soil-temperature.md)
* [1:1.3.4 Water Temperature](1-1.3.4-water-temperature.md)

### Model Implementation

For each weather station, SWAT+ obtains the daily maximum and minimum air temperature from measured records or the weather generator, as chosen in the [tmp](../../../../introduction-1/climate/weather-sta.cli/tmp.md) column of weather-sta.cli. Measured values come from the files listed in [tmp.cli](../../../../introduction-1/climate/tmp.cli-and-temperature-data-files.md), and generated values are based on the monthly statistics in [weather-wgn.cli](../../../../introduction-1/climate/weather-wgn.cli/README.md). Soil temperature is calculated for each soil layer of each standard hydrologic response unit (HRU). SWAT+ estimates most water temperatures from air temperature alone. For routed channels it also calculates a temperature from the mix of incoming water and heat exchange, but that result is not passed downstream, which appears to be a model defect. Values entered in [temperature.cha](../../../../introduction-1/channels/temperature.cha/README.md) currently have no effect on it.

### Changes from SWAT 2009

* Air temperature is prepared for each weather station instead of for each subbasin.
* Hourly air temperature (SWAT 2009 Section 1:1.3.2) is not calculated.
* A mixing and heat exchange calculation was added for routed channels.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. §1:1.3, pp. 39–45. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=61)
