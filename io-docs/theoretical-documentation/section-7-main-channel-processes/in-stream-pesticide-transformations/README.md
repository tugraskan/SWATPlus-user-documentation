# In-Stream Pesticide Transformations

Pesticides that reach a stream can move downstream, break down, escape to the atmosphere, or be stored in the streambed. Where a pesticide ends up depends on how strongly it sorbs to sediment and how long it persists, and these also determine how much of it reaches water users downstream.

SWAT+ uses a mass balance adapted from Chapra (1997), with a well-mixed layer of water over a well-mixed active layer of sediment. Pesticide in each layer is split between dissolved and particulate forms. The two layers exchange pesticide by settling, resuspension, and diffusion.

This section covers:

* [Pesticide in the Water](pesticide-in-the-water/README.md)
* [Pesticide in the Sediment](pesticide-in-the-sediment/README.md)
* [Mass Balance](mass-balance.md)

### Model Implementation

SWAT+ routes every pesticide listed in [constituents.cs](../../../introduction-1/constituents/constituents.cs.md), using properties from [pesticide.pes](../../../introduction-1/databases/pesticide.pes/README.md). In the water, a pesticide can degrade, volatilize, settle, and diffuse into or out of the sediment. In the sediment, it can degrade, be resuspended, diffuse, and be buried.

Degradation can produce daughter compounds, as set in [pest_metabolite.pes](../../../introduction-1/databases/pest_metabolite.pes/README.md). Daughter mass formed in the water is passed downstream only if the daughter is listed after its parent.

These calculations run only on days when the channel has inflow.

### Changes from SWAT 2009

* SWAT 2009 routed one pesticide; SWAT+ routes all listed pesticides.
* SWAT+ adds the formation of daughter compounds in the water and sediment.
* Pesticide properties come from pesticide.pes instead of the basin and water quality files.

### Related literature

* Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:4, p. 493. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=521)
