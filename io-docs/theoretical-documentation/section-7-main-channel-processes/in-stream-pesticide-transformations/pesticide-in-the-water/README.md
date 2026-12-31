# Pesticide in the Water

The water layer is the part of the stream where a pesticide can be carried downstream. Pesticide is added by inflow, by resuspension and diffusion from the streambed sediment, and by the breakdown of a parent compound. It is removed by outflow, degradation, volatilization, settling, and diffusion into the sediment.

This section covers:

* [Solid-Liquid Partitioning](solid-liquid-partitioning.md)
* [Degradation](degradation.md)
* [Volatilization](volatilization.md)
* [Settling](settling.md)
* [Outflow](outflow.md)

### Model Implementation

SWAT+ adds the day's incoming pesticide to the amount already stored in the channel water. It splits this into dissolved and particulate parts, using the [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) value of the pesticide, the organic carbon content of the channel sediment, and the incoming sediment load.

Degradation, volatilization, settling, resuspension, and diffusion are scaled by the travel time through the channel, up to one day. The share of the remaining pesticide that leaves the channel equals the outflow volume divided by the sum of outflow and stored water.

Degradation can be adjusted for water temperature with the [exp\_sed](../../../../introduction-1/basin-1/parameters.bsn/exp_sed.md) switch in parameters.bsn. The temperature used is the volume-weighted mean of the inflow and stored water.

### Changes from SWAT 2009

* The partition coefficient is calculated from the soil adsorption coefficient and sediment carbon content instead of being entered for the channel.
* Degradation has an optional water temperature adjustment.
* Each listed pesticide is handled separately.

### Related literature

* Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:4.1, pp. 494–497. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=522)
