# Section 1: Climate

<figure><img src="../../.gitbook/assets/image (28).png" alt=""><figcaption></figcaption></figure>

The climatic inputs to the model are reviewed first because they provide the moisture and energy that drive all other processes simulated in the watershed. Daily weather is prepared at each weather station and passed to watershed [Spatial Objects](../../introduction/basin/spatial-objects.md).

The climatic processes modeled in SWAT+ consist of precipitation (daily or sub-daily), air temperature, solar radiation, relative humidity, wind speed, and half-hour rainfall fraction, together with snow cover/melt, soil temperature, water temperature, elevation lapse adjustments, and atmospheric $\text{CO}_{2}$ customization. See **Source Code Implementation** below for the SWAT+ climate driver routine and weather input file mappings.

## Source Code Implementation

Daily weather is prepared for each weather station (`wst`) in [`climate_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L59-L275), called daily from [`time_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L214), and then passed to spatial objects defined in [Spatial Objects](../../introduction/basin/spatial-objects.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Weather station assignments | `wst` | [weather-sta.cli](../../introduction-1/climate/weather-sta.cli/README.md) |
| Weather generator statistics | `wgn` | [weather-wgn.cli](../../introduction-1/climate/weather-wgn.cli/README.md) |
