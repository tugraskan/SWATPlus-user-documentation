# Chapter 1:4 Climate Customization

Weather records rarely describe every part of a watershed, or every climate that a study needs to test. In mountainous watersheds, orographic effects make temperature and precipitation at one station differ from those on the surrounding slopes. Studies of climate change ask how a watershed would respond to a different climate, including a higher atmospheric carbon dioxide concentration, which affects plant growth and water use. This chapter covers these two customizations:

* [1:4.1 Elevation Lapse Rates](1-4.1-elevation-lapse-rates.md)
* [1:4.2 Climate Change](1-4.2-climate-change.md)

### Model Implementation

The elevation adjustment is switched on with [lapse](../../../introduction-1/basin-1/codes.bsn/lapse.md) in codes.bsn. The rates are [plaps](../../../introduction-1/basin-1/parameters.bsn/plaps.md) and [tlaps](../../../introduction-1/basin-1/parameters.bsn/tlaps.md) in parameters.bsn. SWAT+ compares the elevation of each object with that of the weather station's gage, or of its weather generator station when the variable is simulated. The adjustment is applied to standard HRUs only; channels, reservoirs, and simplified HRUs use the station values, which appears to be a defect in source code.

Annual carbon dioxide concentrations are read from [co2_yr.dat](../../../introduction-1/climate/co2_yr.dat/README.md). Without that file, the [co2](../../../introduction-1/basin-1/parameters.bsn/co2.md) value in parameters.bsn applies to every year. The concentration affects canopy resistance in the Penman-Monteith method and the radiation-use efficiency of plants.

SWAT+ also has calculations for monthly adjustments to precipitation, temperature, solar radiation, and relative humidity, but no input sets them, which appears to be a defect in source code. To simulate those changes, edit the weather inputs.

### Changes from SWAT 2009

* Up to ten elevation bands per subbasin are replaced by one elevation adjustment for each standard HRU.
* Lapse rates are set once for the whole watershed, rather than for each subbasin.
* Carbon dioxide is given as an annual series or one watershed value, rather than for each subbasin.
* Weather forecast periods are not simulated.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. §1:4, pp. 90–95. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=112)
