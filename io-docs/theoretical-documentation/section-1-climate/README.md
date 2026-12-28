# Section 1: Climate

<figure><img src="../../.gitbook/assets/image (28).png" alt="Storm clouds, dry grass, cumulus clouds and lightning"><figcaption></figcaption></figure>

The climatic inputs to the model are reviewed first because they provide the moisture and energy that drive all other processes simulated in the watershed.

The climatic processes modeled in SWAT+ consist of precipitation (daily or sub-daily), air temperature, solar radiation, relative humidity, wind speed, and half-hour rainfall fraction, together with snow cover/melt, soil temperature, water temperature, elevation lapse adjustments, and atmospheric $\text{CO}_{2}$ customization.

The chapters of this section cover:

* [Chapter 1:1 Energy](chapter-1-1-energy/README.md)
* [Chapter 1:2 Atmospheric Water](chapter-1-2-atmospheric-water/README.md)
* [Chapter 1:3 Weather Generator](chapter-1-3-weather-generator/README.md)
* [Chapter 1:4 Climate Customization](chapter-1-4-climate-customization/README.md)

### Model Implementation

SWAT+ prepares the weather for every weather station at the start of each simulation day, using measured records or the weather generator. Each of the watershed [spatial objects](../../introduction/basin/spatial-objects.md) then uses the weather from its assigned station to drive its energy, hydrology, and water-quality calculations. Processes such as snowmelt and soil temperature are calculated afterward for the individual objects.

### Changes from SWAT 2009

* Weather is prepared for each weather station and used by the spatial objects assigned to it, instead of being organized by subbasin.
* [Elevation lapse adjustments](chapter-1-4-climate-customization/1-4.1-elevation-lapse-rates.md) replace the subbasin elevation bands. When switched on, they are applied to each hydrologic response unit (HRU); channels, reservoirs, and simplified HRUs use the station weather unadjusted.
* [Atmospheric $\text{CO}_{2}$](chapter-1-4-climate-customization/1-4.2-climate-change.md) can vary by year.
* The [monthly climate adjustment factors](chapter-1-4-climate-customization/1-4.2-climate-change.md) currently have no effect because no input fills them.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 1 introduces climatic inputs and weather generation. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=50)
