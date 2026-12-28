# 1:2.5 Snow Melt

Snow melt is controlled by the air and snow pack temperature, the seasonal melting rate, and the areal coverage of snow. Melt water contributes to runoff and percolation in the same way as rainfall, but it does not carry the erosive energy of falling rain. This section covers:

* [1:2.5.1 Snow Pack Temperature](1-2.5.1-snow-pack-temperature/README.md)
* [1:2.5.1.1 Snow Melt Equation](1-2.5.1-snow-pack-temperature/1-2.5.1.1-snow-melt-equation.md)

### Model Implementation

SWAT+ calculates snow melt once a day for each HRU, using the parameters in [snow.sno](../../../../introduction-1/hydrology/snow.sno/README.md). The melt is added to the water available for runoff and percolation and is left out of rainfall erosivity. In sub-daily simulations it is spread evenly over the time steps of the day. One exception, which appears to be a model defect, is that impervious urban areas do not receive it in sub-daily Green–Ampt runoff.

The snow pack temperature used in the melt calculation does not carry over from one day to the next, which also appears to be a model defect.

Simplified HRUs use a fixed rule: when mean air temperature is 0 °C or above, up to 4.57 mm of snow water melts per day for each degree above 0 °C.

### Changes from SWAT 2009

* Melt settings are chosen for each HRU instead of once for the whole watershed.
* Melt starts when the day's maximum air temperature exceeds the melt temperature. The 2009 documentation describes a threshold on snow pack temperature.
* Simplified HRUs, with their own melt rule, were added.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. §1:2.5, pp. 59–61. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=81)
