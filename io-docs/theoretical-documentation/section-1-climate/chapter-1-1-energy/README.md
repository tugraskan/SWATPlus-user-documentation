# Chapter 1:1 Energy

Once water is introduced to the system as precipitation, available energy—specifically solar radiation and air temperature—exerts a major control on the movement of water in the land phase of the hydrologic cycle. Processes strongly affected by energy inputs include snowfall, snowmelt, evapotranspiration, plant growth, and organic matter turnover.

SWAT+ prepares daily air temperature as well as clear-sky and actual solar radiation at the weather-station level, while soil temperature and stream water temperature are computed at the HRU and channel object levels. This chapter covers:

* **[1:1.1 Sun-Earth Relationships](sun-earth-relationships/README.md)** — Earth–Sun distance, solar declination, solar noon, sunrise/sunset hour angle, and daylength.
* **[1:1.2 Solar Radiation](solar-radiation/README.md)** — Extraterrestrial, clear-sky, daily, hourly, and net radiation.
* **[1:1.3 Temperature](1-1.3-temperature/README.md)** — Daily air temperature, soil temperature, and water temperature.

*(Note: Measured wind speed and height adjustment, formerly numbered 1:1.4, are documented alongside generated wind speed in [1:3.6a Measured Wind Speed and Height](../chapter-1-3-weather-generator/1-3.6a-measured-wind-speed.md)).*

### Source Code Implementation

The daily simulation loop reads or generates the weather before it processes the spatial objects:

[`time_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L214)

```fortran
          call climate_control      !! read in/generate weather
```

This [climate control routine](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L61-L113) prepares air temperature and solar radiation for each weather station. Gage records and the weather generator are covered in [1:1.3.1 Daily Air Temperature](1-1.3-temperature/1-1.3.1-daily-air-temperature.md) and [1:1.2.3 Daily Solar Radiation](solar-radiation/1-1.2.3-daily-solar-radiation.md).

Later in the same day, the command loop processes the HRUs and channels, where soil temperature and routed stream water temperature are calculated (see [1:1.3 Temperature](1-1.3-temperature/README.md)):

[`time_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L249)

```fortran
          call command              !! command loop
```
