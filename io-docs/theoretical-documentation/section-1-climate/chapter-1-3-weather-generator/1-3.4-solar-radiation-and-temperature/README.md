# 1:3.4 Solar Radiation & Temperature

Maximum temperature, minimum temperature, and solar radiation drive snow melt, evapotranspiration, and plant growth, and they are not independent of one another or of the previous day. The procedure used to generate their daily values (Richardson, 1981; Richardson and Wright, 1984) is based on the weakly stationary generating process presented by Matalas (1967). Daily residuals that are serially correlated and cross-correlated are scaled by monthly standard deviations and added to monthly means that are adjusted for wet or dry days. This section covers:

* [1:3.4.1 Daily Residuals](1-3.4.1-daily-residuals.md)
* [1:3.4.2 Generated Values](1-3.4.2-generated-values.md)
* [1:3.4.3 Adjustment for Clear/Overcast Conditions](1-3.4.3-adjustment-for-clear-overcast-conditions/README.md)

### Model Implementation

SWAT+ generates temperature and solar radiation for a weather station when [weather-sta.cli](../../../../introduction-1/climate/weather-sta.cli/README.md) marks them as simulated, or when a measured value is missing. The monthly means and standard deviations come from [weather-wgn.cli](../../../../introduction-1/climate/weather-wgn.cli/README.md).

Two behaviors appear to be defects:

* Generated solar radiation equals the monthly average every day, so the wet-day and random adjustments have no effect.
* The daily residuals are limited to between -1 and 1, so generated temperatures stay within one standard deviation of the monthly mean adjusted for wet or dry days.

### Changes from SWAT 2009

* Values are generated for each weather station instead of each subbasin.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 1:3.4 (Solar Radiation & Temperature), pp. 76–81. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=98)
* Matalas, N. C. (1967). Mathematical assessment of synthetic hydrology. *Water Resources Research*, 3(4), 937–945.
* Richardson, C. W. (1981). Stochastic simulation of daily precipitation, temperature, and solar radiation. *Water Resources Research*, 17(1), 182–190. [DOI](https://doi.org/10.1029/WR017i001p00182)
* Richardson, C. W., and D. A. Wright. (1984). *WGEN: A Model for Generating Daily Weather Variables*. U.S. Department of Agriculture, Agricultural Research Service, ARS-8.
