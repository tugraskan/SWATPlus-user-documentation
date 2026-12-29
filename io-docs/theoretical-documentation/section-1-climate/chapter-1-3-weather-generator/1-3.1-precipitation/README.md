# 1:3.1 Precipitation

Precipitation is generated first because whether a day is wet or dry affects the other weather values. The daily precipitation generator is a Markov chain-skewed model (Nicks, 1974). A first-order Markov chain defines each day as wet or dry, so the chance of rain depends on whether the previous day was wet. When a wet day is generated, a skewed distribution gives the amount of precipitation. This section covers:

* [1:3.1.1 Occurrence of Wet or Dry Day](1-3.1.1-occurrence-of-wet-or-dry-day.md)
* [1:3.1.2 Amount of Precipitation](1-3.1.2-amount-of-precipitation.md)

### Model Implementation

SWAT+ generates precipitation when [weather-sta.cli](../../../../introduction-1/climate/weather-sta.cli/README.md) marks a station's precipitation as simulated, and to fill missing values in measured records (see [1:2.1 Precipitation](../../chapter-1-2-atmospheric-water/1-2.1-precipitation.md)). The monthly statistics come from [weather-wgn.cli](../../../../introduction-1/climate/weather-wgn.cli/README.md): the chance of a wet day after a dry day and after a wet day, the number of wet days, and the average, standard deviation, and skew of precipitation.

Precipitation is prepared one day ahead. A monthly correction factor, calculated at the start of the run, keeps the generated wet-day amounts close to the monthly average.

Two behaviors appear to be defects:

* The wet or dry status used to generate a day's rain comes from two days earlier, not the previous day.
* In sub-daily runs, a station with simulated precipitation receives no rain.

### Changes from SWAT 2009

* Daily amounts always use the skewed distribution; the exponential distribution option was removed.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 1:3.1 (Precipitation), pp. 66–68. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=88)
* Nicks, A. D. (1974). Stochastic generation of the occurrence, pattern and location of maximum amount of daily rainfall. In *Proc. Symposium on Statistical Hydrology*, Tucson, AZ, Aug.-Sept. 1971, pp. 154–171. USDA Miscellaneous Publication 1275.
