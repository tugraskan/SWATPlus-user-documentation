# Growth Constraints

Plant growth may be reduced due to extreme temperatures and insufficient water, nitrogen, or phosphorus. The amount of stress from each of these is calculated on a daily basis. Each stress is 0.0 under optimal conditions and approaches 1.0 as conditions depart from the optimum.

- [Water Stress](water-stress.md): too little soil water.
- [Aeration Stress](aeration-stress.md): too much soil water.
- [Salinity Stress](salinity-stress.md): dissolved salts in the soil water.
- [Temperature Stress](temperature-stress.md): air temperatures away from the plant's optimum.
- [Nitrogen Stress](nitrogen-stress.md): too little nitrogen in the plant biomass.
- [Phosphorus Stress](phosphorus-stress.md): too little phosphorus in the plant biomass.

The way the stresses combine to reduce growth is described under [Actual Growth](../actual-growth/README.md).

### Model Implementation

SWAT+ calculates the stresses each day for every plant that is growing and not dormant. A basin setting in [codes.bsn](../../../../introduction-1/basin-1/codes.bsn/nostress.md) can switch off all growth stresses, or only the nitrogen and phosphorus stresses.

The switch also affects management rules that act on plant stress. With all stresses off, a rule in [lum.dtl](../../../../introduction-1/decision-tables/lum.dtl/README.md) that starts irrigation when the plant is short of water does not trigger. With either setting, a rule that applies fertilizer when the plant is short of nitrogen does not trigger.

### Changes from SWAT 2009

- Excess soil water (poor aeration) and salinity are included as stresses, in addition to water, temperature, nitrogen, and phosphorus.

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. §5:3.1, pp. 347–349. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=373)
