# Chapter 1:1 Energy

Once water is introduced to the system as precipitation, available energy—specifically solar radiation and air temperature—exerts a major control on the movement of water in the land phase of the hydrologic cycle. Processes strongly affected by energy inputs include snowfall, snowmelt, evapotranspiration, plant growth, and organic matter turnover.

SWAT+ prepares daily air temperature as well as clear-sky and actual solar radiation at the weather-station level, while soil temperature and stream water temperature are computed at the HRU and channel object levels. This chapter covers:

* **1:1.1 Sun-Earth Relationships** — Earth–Sun distance, solar declination, solar noon, sunrise/sunset hour angle, and daylength.
* **1:1.2 Solar Radiation** — Extraterrestrial, clear-sky, daily, hourly, and net radiation.
* **1:1.3 Temperature** — Daily air temperature, soil temperature, and water temperature.

*(Note: Measured wind speed and height adjustment, formerly numbered 1:1.4, are documented alongside generated wind speed in [1:3.6a Measured Wind Speed and Height](../chapter-1-3-weather-generator/1-3.6a-measured-wind-speed.md)).*

## Source Code Implementation

In [`climate_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L61-L113), SWAT+ prepares daily air temperature and maximum clear-sky and actual solar radiation (via [`cli_clgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L68-L120)), while soil temperature ([`stmp_solt.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/stmp_solt.f90#L54-L140)) and stream water temperature are computed at the HRU and channel object levels.
