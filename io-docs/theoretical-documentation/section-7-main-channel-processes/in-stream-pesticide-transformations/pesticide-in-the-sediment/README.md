# Pesticide in the Sediment

A layer of active sediment on the streambed can store pesticide and release it later, long after it entered the stream. Pesticide is added to this layer by settling and diffusion from the water, and by the breakdown of a parent compound. It is removed by degradation, resuspension, diffusion into the water, and burial below the active layer.

This section covers:

* [Solid-Liquid Partitioning](solid-liquid-partitioning.md)
* [Degradation](degradation.md)
* [Resuspension](resuspension.md)
* [Diffusion](diffusion.md)
* [Burial](burial.md)

### Model Implementation

SWAT+ keeps a store of pesticide in the sediment of each channel, using properties from [pesticide.pes](../../../../introduction-1/databases/pesticide.pes/README.md). Sediment also receives dissolved water pesticide above the solubility limit.

The solubility limit is currently applied at a level 1,000 times higher than the [solubility](../../../../introduction-1/databases/pesticide.pes/solub.md) entered, so it rarely moves pesticide to the sediment.

Pesticide in the sediment stays in its channel and does not move downstream with the streambed material. Sediment processes, including degradation, are calculated only on days when the channel has inflow.

### Changes from SWAT 2009

* Each listed pesticide has its own sediment store.
* SWAT+ adds the formation of daughter compounds in the sediment.
* Dissolved pesticide above the solubility limit is moved to the sediment.

### Related literature

* Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:4.2, pp. 498–501. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=526)
