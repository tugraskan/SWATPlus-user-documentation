# Sediment in Water Bodies

Reservoirs and wetland surface stores receive sediment with inflow. SWAT+ treats each water body as a completely mixed system: incoming sediment is instantaneously distributed throughout the stored water volume to form a single suspended sediment concentration. When that concentration exceeds the equilibrium level, part of the suspended load settles out, and the remaining suspended sediment can leave in released water.

- [Sediment mass balance and initial storage](mass-balance.md) tracks daily sediment storage from inflow, settling, and outflow, along with initial storage setup.
- [Sediment settling and its inputs](settling.md) describes suspended sediment concentration, particle-size-based settling, and equilibrium concentration.
- [Sediment outflow](sediment-outflow.md) describes how released water exports suspended sediment remaining after settling.

### Model Implementation

Reservoirs and HRU wetland, pond, and paddy stores share the same sediment settling and export calculation, using parameters from [sediment.res](../../../introduction-1/reservoirs/sediment.res/README.md). For reservoirs, it runs before precipitation, outflow, evaporation, and seepage are applied to storage, and only on the decision-table release path; the condition-table release path skips sediment settling and export. For wetlands and paddies, it runs after seepage and release deductions, followed by an additional dry-flush sediment calculation when initial ponding depth is near zero and outflow occurs.

### Changes from SWAT 2009

- SWAT 2009 described identical sediment routines across four water-body types: ponds, wetlands, reservoirs, and potholes.
- SWAT+ uses one shared sediment routine for reservoir objects and HRU surface stores, with different call timing between reservoirs and field impoundments.
- Field impoundments also add a dry-flush sediment calculation when an almost empty store produces outflow.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 8:2, p. 533. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=562)
