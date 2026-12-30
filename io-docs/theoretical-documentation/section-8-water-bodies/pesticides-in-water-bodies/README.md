# Pesticides in Water Bodies

SWAT+ incorporates a simple mass balance developed by Chapra (1997) to model the transformation and transport of pesticides in water bodies. The model assumes a well-mixed layer of water overlying a benthic sediment layer. Figure 8:4-1 illustrates the mechanisms affecting the pesticide mass balance in water bodies.

SWAT+ defines reservoirs as well as local impoundments such as ponds, wetlands, and depressional areas, but water-body pesticide processes are simulated only in reservoirs once constructed and when stored water exceeds 1 cubic meter.

![Figure 8:4-1: Pesticide mass balance for a well-mixed reservoir water column and benthic sediment layer (after Chapra, 1997).](../../../.gitbook/assets/Figure_8-4-1.svg)

- [Pesticide in the Water](pesticide-in-the-water/README.md) describes solid-liquid partitioning, degradation, volatilization, settling, and outflow in the reservoir water column.
- [Pesticide in the Sediment](pesticide-in-the-sediment/README.md) describes solid-liquid partitioning, degradation, resuspension, diffusion, and burial in the benthic sediment layer.
- [Mass Balance](mass-balance.md) combines the water-column and benthic sediment fluxes into the daily reservoir pesticide mass balance.

### Model Implementation

Water-body pesticide routing runs in reservoirs only, after the daily water balance and nutrient routine, on both decision-table and condition-table release paths once the reservoir is operational and stored water exceeds 1 cubic meter. Parameters come from [pesticide.pes](../../../introduction-1/databases/pesticide.pes/README.md) and [sediment.res](../../../introduction-1/reservoirs/sediment.res/README.md). The pesticide call for HRU wetlands, ponds, and paddies is commented out, so local impoundments do not simulate pesticide fate or transport. Sequential water-column updates, daughter-metabolite tracking, and partitioning overrides are detailed on the individual process pages.

### Changes from SWAT 2009

- SWAT 2009 restricted water-body pesticide modeling to reservoirs while excluding ponds, wetlands, and potholes; SWAT+ retains the Chapra (1997) reservoir-only framework for all active basin pesticides.
- SWAT+ adds parent-to-daughter metabolite generation in both the water column and benthic sediment layers and derives partitioning from organic-carbon adsorption and suspended or benthic sediment properties rather than the octanol–water coefficient.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 8:4, pp. 550–551. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=579)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
