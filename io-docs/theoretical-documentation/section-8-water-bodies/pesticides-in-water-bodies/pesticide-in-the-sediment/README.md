# Pesticide In The Sediment

Pesticide in the sediment layer underlying a water body is increased through addition of mass by settling and diffusion from the water. The amount of pesticide in the sediment layer is reduced through removal by degradation, resuspension, diffusion into the overlying water, and burial.

In SWAT+, benthic sediment pesticide transformations are simulated for reservoirs when at least one pesticide is active and stored water volume exceeds 1 cubic meter. Each process updates the sediment pesticide store sequentially over the daily time step:

- [Solid-Liquid Partitioning](solid-liquid-partitioning.md) describes how benthic pesticide is partitioned between dissolved pore-water and sediment-sorbed phases.
- [Degradation](degradation.md) describes first-order chemical and biological decay of pesticide in the active sediment layer and metabolite formation.
- [Resuspension](resuspension.md) describes the return of pesticide from the active sediment layer back to the overlying water column.
- [Diffusion](diffusion.md) describes bidirectional diffusive exchange of dissolved pesticide across the sediment-water interface.
- [Burial](burial.md) describes permanent removal of pesticide from the active sediment layer into deeper sediment.

### Changes from SWAT 2009

SWAT 2009 described a common benthic sediment pesticide model for water bodies. In SWAT+, the water-body pesticide routine runs only for reservoirs (the wetland call is commented out) and skips days when stored volume does not exceed 1 cubic meter. Individual sediment processes also depart from SWAT 2009 in ways documented on the child pages, including a fixed-constant benthic partitioning overwrite, an altered diffusive mixing velocity formula and sediment-record lookup, and a benthic metabolite calculation that references water-column decay.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=584)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
