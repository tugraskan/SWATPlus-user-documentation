# 1:3.4.3 Adjustment for Clear/Overcast Conditions

Maximum temperature and solar radiation are lower on overcast or wet days than on clear or dry days. To represent this, the monthly average daily maximum temperature and solar radiation are adjusted for wet or dry conditions before the daily values are generated. The wet-day and dry-day averages are chosen so that, weighted by the number of wet and dry days, they still give the monthly average. This section covers:

* [1:3.4.3.1 Maximum Temperature](1-3.4.3.1-maximum-temperature.md)
* [1:3.4.3.2 Solar Radiation](1-3.4.3.2-solar-radiation.md)

### Model Implementation

SWAT+ applies the adjustment only to values it generates, not to measured records. A day counts as wet for this purpose when it has any precipitation. The share of wet days in each month comes from the statistics in [weather-wgn.cli](../../../../../introduction-1/climate/weather-wgn.cli/README.md).

The solar radiation adjustment appears to be defective in source code: generated solar radiation equals the monthly average every day.

### Changes from SWAT 2009

* The maximum temperature adjustment is unchanged.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 1:3.4.3 (Adjustment for Clear/Overcast Conditions), pp. 79–81. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=101)
