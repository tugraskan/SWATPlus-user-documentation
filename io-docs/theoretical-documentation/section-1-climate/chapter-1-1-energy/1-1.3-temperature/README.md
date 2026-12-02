---
icon: temperature-full
---

# 1:1.3 Temperature

Temperature influences a number of physical, chemical, and biological processes. Plant production is strongly temperature dependent, as are organic matter decomposition and mineralization. Daily maximum and minimum air temperatures may be read from station files or generated from average monthly weather-generator values, while soil temperature and stream water temperature are derived from air temperature and other climatic drivers:

* [1:1.3.1 Daily Air Temperature](1-1.3.1-daily-air-temperature.md)
* [1:1.3.3 Soil Temperature](1-1.3.3-soil-temperature.md)
* [1:1.3.4 Water Temperature](1-1.3.4-water-temperature.md)

## Source Code Implementation

Daily maximum and minimum air temperatures are prepared at the weather-station level in [`climate_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L61-L88), while soil temperature ([`stmp_solt.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stmp_solt.f90#L54-L140)) and water temperature ([`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L126-L452) and related surface/channel routines) are computed at the HRU and channel object levels.
