---
icon: sun-bright
---

# 1:1.2 Solar Radiation

Solar radiation is the main source of energy for the processes that move water and grow plants in a watershed, including evapotranspiration, snowmelt, soil warming, and photosynthesis. The amount reaching the ground depends first on the position of the Earth and Sun, then on losses in the atmosphere and cloud cover, and finally on how much the surface reflects or emits. This section follows that path, from the top of the atmosphere to the net energy available at the ground:

* [1:1.2.1 Extraterrestrial Radiation](1-1.2.1-extraterrestrial-radiation.md)
* [1:1.2.2 Solar Radiation under Cloudless Skies](1-1.2.2-solar-radiation-under-cloudless-skies.md)
* [1:1.2.3 Daily Solar Radiation](1-1.2.3-daily-solar-radiation.md)
* [1:1.2.4 Hourly Solar Radiation](1-1.2.4-hourly-solar-radiation.md)
* [1:1.2.5 Daily Net Radiation](1-1.2.5-daily-net-radiation.md)
* [1:1.2.6 Net Long-Wave Radiation](1-1.2.6-net-long-wave-radiation.md)

### Model Implementation

Each day SWAT+ calculates the maximum possible solar radiation for every weather station. The actual daily radiation is either measured or generated, with measured days marked as missing filled by the weather generator. The choice is set in the [slr](../../../../introduction-1/climate/weather-sta.cli/slr.md) column of weather-sta.cli. Measured values come from the files listed in [slr.cli](../../../../introduction-1/climate/slr.cli-and-solar-radiation-data-files.md). Generated values currently equal the station's [monthly average radiation](../../../../introduction-1/climate/weather-wgn.cli/slr_ave.md) in weather-wgn.cli, with no day-to-day variation, which appears to be a model defect. Net radiation is calculated for each standard HRU when the evapotranspiration method set in [codes.bsn](../../../../introduction-1/basin-1/codes.bsn/pet.md) needs it, using the reflectivity of the surface, which depends on snow, plant cover, and [soil albedo](../../../../introduction-1/soils/soils.sol/alb.md) in soils.sol. Simplified HRUs use a simpler calculation.

### Changes from SWAT 2009

* Radiation inputs and calculations are organized by weather station instead of by subbasin.
* Hourly radiation is not calculated.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. §1:1.2, pp. 32–38. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=54)
