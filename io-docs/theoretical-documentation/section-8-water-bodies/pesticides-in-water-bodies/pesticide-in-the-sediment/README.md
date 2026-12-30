# Pesticide In The Sediment

Pesticide in the sediment layer underlying a water body is increased through addition of mass by settling and diffusion from the water. The amount of pesticide in the sediment layer is reduced through removal by degradation, resuspension, diffusion into the overlying water, and burial.

- [Solid-Liquid Partitioning](solid-liquid-partitioning.md) describes how benthic pesticide is partitioned between dissolved pore-water and sediment-sorbed phases.
- [Degradation](degradation.md) describes first-order chemical and biological decay of pesticide in the active sediment layer and metabolite formation.
- [Resuspension](resuspension.md) describes the return of pesticide from the active sediment layer back to the overlying water column.
- [Diffusion](diffusion.md) describes bidirectional diffusive exchange of dissolved pesticide across the sediment-water interface.
- [Burial](burial.md) describes permanent removal of pesticide from the active sediment layer into deeper sediment.

### Model Implementation

SWAT+ simulates benthic sediment pesticide transformations for reservoirs when at least one basin pesticide is active and stored reservoir volume exceeds 1 cubic meter, using compound properties from [pesticide.pes](../../../../introduction-1/databases/pesticide.pes/README.md) and bed properties from [sediment.res](../../../../introduction-1/reservoirs/sediment.res/README.md). Each day, after settling adds particulate pesticide from the water column, the active benthic pool is updated sequentially through resuspension, diffusive exchange across the sediment-water interface, first-order degradation with daughter-metabolite updates, and burial into deeper sediment. The wetland pesticide call is commented out in the current source, so benthic pesticide processes do not execute for wetlands.

Individual sediment processes also depart from the idealized equations because of implementation details documented on the child pages, including a hardcoded benthic partitioning overwrite, an altered diffusive mixing velocity formula and sediment-record lookup, and a benthic metabolite calculation that references water-column decay.

### Changes from SWAT 2009

- SWAT+ retains the Chapra (1997) benthic sediment pesticide processes from SWAT 2009 §8:4.2 for active basin pesticides in reservoirs when stored volume exceeds 1 cubic meter.
- SWAT+ adds daughter-metabolite tracking during benthic degradation.
- The active benthic pesticide pool is updated sequentially after water-column settling and each sediment process rather than evaluating all daily fluxes from a single start-of-day mass.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.2, p. 555. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=584)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
