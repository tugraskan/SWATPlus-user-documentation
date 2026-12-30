# Heavy Metal Routing

Heavy metals are pollutants that can harm aquatic life and drinking water. Many of them exist in several valence states, and how soluble they are often depends on the state. These processes are too complex to model directly, so SWAT 2009 moved heavy metals with the water by simple mass balance, with no in-stream transformations.

### Model Implementation

SWAT+ does not currently carry heavy metals through channels. A routed channel passes no metal mass downstream, so loads that enter it stop there. Only a channel 1 meter long or shorter passes its inflow on.

Metals to be simulated are listed in [constituents.cs](../../introduction-1/constituents/constituents.cs.md). Loads can be defined with export coefficients in [exco_hmet.exc](../../introduction-1/point-sources-and-inlets/exco_hmet.exc/hmet_ihmet.md) and delivery ratios in [dr_hmet.del](../../introduction-1/routing-units/dr_hmet.del/hmet_ihmet.md). Point source time series do not add metals.

No in-stream heavy metal processes are calculated.

### Changes from SWAT 2009

* SWAT 2009 routed heavy metals through the channel network; SWAT+ does not.
* SWAT 2009 added heavy metal loads through point source inputs; SWAT+ point source time series do not add them.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:6, p. 512. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=540)
