# 1:3.2 Maximum Half-Hour Rainfall

The [maximum half-hour rainfall fraction](../../chapter-1-2-atmospheric-water/1-2.2-maximum-half-hour-rainfall.md), the share of a day's rain that falls in its most intense 30 minutes, is required to calculate the peak flow rate for runoff. Because that intensity varies from storm to storm, the weather generator produces it in two steps: a representative fraction for each month is calculated from observed extreme half-hour rainfall, and a daily value is then drawn from a triangular distribution around it, with an upper limit that depends on the day's rainfall. This section covers:

* [1:3.2.1 Monthly Maximum Half-Hour Rain](1-3.2.1-monthly-maximum-half-hour-rain.md)
* [1:3.2.2 Daily Maximum Half-Hour Rain Value](1-3.2.2-daily-maximum-half-hour-rain-value.md)

### Model Implementation

The monthly fractions are calculated once for each generator station at the start of the run. The extreme half-hour rainfall and the number of years of record come from [weather-wgn.cli](../../../../introduction-1/climate/weather-wgn.cli/README.md), and the adjustment factor [adj_pkrt](../../../../introduction-1/basin-1/parameters.bsn/adj_pkrt.md) from parameters.bsn. The daily value is drawn for every weather station on every simulation day. The [sed_det](../../../../introduction-1/basin-1/codes.bsn/sed_det.md) setting in codes.bsn, which in SWAT 2009 chose between the daily and monthly values, now chooses the peak runoff rate method.

Changing adj_pkrt through calibration appears to have no effect, because the monthly fractions are not recalculated afterward.

### Changes from SWAT 2009

* The daily value is generated on every day, not only on days with surface runoff.
* The option to use the monthly fraction for every day of the month was removed.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 1:3.2 (Maximum Half-Hour Rainfall), pp. 68–70. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=90)
