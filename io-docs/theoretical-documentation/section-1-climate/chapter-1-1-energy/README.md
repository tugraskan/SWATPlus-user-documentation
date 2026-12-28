# Chapter 1:1 Energy

Once water is introduced to the system as precipitation, available energy—specifically solar radiation and air temperature—exerts a major control on the movement of water in the land phase of the hydrologic cycle. Processes strongly affected by energy inputs include snowfall, snowmelt, evapotranspiration, plant growth, and organic matter turnover.

This chapter covers:

* **[1:1.1 Sun-Earth Relationships](sun-earth-relationships/README.md)** — Earth–Sun distance, solar declination, solar noon, sunrise/sunset hour angle, and daylength.
* **[1:1.2 Solar Radiation](solar-radiation/README.md)** — Extraterrestrial, clear-sky, daily, and net radiation, and the status of hourly radiation.
* **[1:1.3 Temperature](1-1.3-temperature/README.md)** — Daily air temperature, soil temperature, and water temperature.

*(Note: Measured wind speed and height adjustment, formerly numbered 1:1.4, are documented alongside generated wind speed in [1:3.6a Measured Wind Speed and Height](../chapter-1-3-weather-generator/1-3.6a-measured-wind-speed.md)).*

### Model Implementation

At the start of each simulation day, SWAT+ obtains air temperature and solar radiation for every weather station from measured records or the weather generator, and calculates the day's maximum possible solar radiation. Later the same day, it calculates soil temperature for each standard hydrologic response unit (HRU) and water temperature for each channel. The channel water temperature that accounts for the mix of incoming water is not passed downstream, where an estimate from air temperature is used instead. This appears to be a model defect.

### Changes from SWAT 2009

* Weather is handled by weather station instead of by subbasin.
* Sun angle and daylength use the latitude of the weather generator station instead of the subbasin.
* Hourly air temperature and hourly solar radiation amounts are not calculated.
* A channel water temperature calculation that accounts for the mix of incoming water was added.
* Wind speed is now documented in [Chapter 1:3](../chapter-1-3-weather-generator/1-3.6a-measured-wind-speed.md).

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 1, Chapter 1 (Energy). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=51)
