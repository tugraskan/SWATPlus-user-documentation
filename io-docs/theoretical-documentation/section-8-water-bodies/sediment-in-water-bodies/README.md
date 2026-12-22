# Sediment in Water Bodies

Reservoirs and wetland surface stores receive sediment with inflow. SWAT+ treats each water body as a completely mixed system: incoming sediment is instantaneously distributed throughout the stored water volume to form a single suspended sediment concentration. When that concentration exceeds the equilibrium level, part of the suspended load settles out, and the remaining suspended sediment can leave in released water.

- [Sediment mass balance and initial storage](mass-balance.md) tracks daily sediment storage from inflow, settling, and outflow, along with initial storage setup.
- [Sediment settling and its inputs](settling.md) describes suspended sediment concentration, particle-size-based settling, and equilibrium concentration.
- [Sediment outflow](sediment-outflow.md) describes how released water exports suspended sediment remaining after settling.

### Changes from SWAT 2009

SWAT 2009 described identical sediment routines across four water-body types (ponds, wetlands, reservoirs, and potholes). SWAT+ shares a single water-body sediment routine between reservoirs and HRU wetland, pond, and paddy stores, but the calling order differs: reservoirs run sediment settling only on the decision-table release path before water-balance storage updates (skipping it on the condition-table path), whereas wetlands and paddies run it after seepage and release deductions and apply an additional dry-flush sediment check.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 8:2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=562)
