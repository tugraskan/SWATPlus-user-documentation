# Pesticide in the Water

Pesticide in a well-mixed water body is increased through addition of mass in inflow, resuspension, diffusion from the sediment layer, and daughter-metabolite formation from parent pesticide degradation in the water column. The amount of pesticide in a well-mixed water body is reduced through removal in outflow, degradation, volatilization, settling, and diffusion into the underlying sediment.

- [Solid-Liquid Partitioning](solid-liquid-partitioning.md) describes how total water-column pesticide is partitioned between dissolved and particulate (sediment-sorbed) phases.
- [Degradation](degradation.md) describes first-order pesticide decay and daughter-metabolite formation in the water column.
- [Volatilization](volatilization.md) describes loss of dissolved pesticide from the water column to the atmosphere.
- [Settling](settling.md) describes transport of particulate-bound pesticide from the water column to the benthic sediment layer.
- [Outflow](outflow.md) describes export of dissolved and sorbed pesticide from the reservoir with released water.

### Model Implementation

When stored reservoir volume exceeds 1 cubic meter, SWAT+ loops over each active basin pesticide using parameters from [pesticide.pes](../../../../introduction-1/databases/pesticide.pes/README.md) and [sediment.res](../../../../introduction-1/reservoirs/sediment.res/README.md). Each day, the water-column mass is initialized from carried storage plus incoming load and updated sequentially through partitioning, degradation (including daughter-metabolite additions), volatilization, settling, resuspension and diffusion exchanges with the benthic layer, and dissolved followed by sorbed outflow.

### Changes from SWAT 2009

- SWAT+ retains the Chapra (1997) water-column processes from SWAT 2009 §8:4.1 for all active basin pesticides when stored reservoir volume exceeds 1 cubic meter.
- SWAT+ adds daughter-metabolite formation during water-column degradation.
- The water-column pesticide pool is updated sequentially after each process rather than evaluating all daily fluxes from a single start-of-day mass.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.1, p. 551. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=580)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
