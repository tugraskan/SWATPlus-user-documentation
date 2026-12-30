# Actual Growth

Actual growth varies from potential growth due to extreme temperatures, water deficiencies, and nutrient deficiencies. This chapter reviews the growth constraints, the settings that can be used to ignore them, and the effects on crop yield.

- [Growth Constraints](growth-constraints/README.md): the daily water, temperature, nitrogen, and phosphorus stresses.
- [Actual Growth](actual-growth/README.md): how the stresses reduce potential growth.
- [Actual Yield](actual-yield/README.md): the effects of water deficits and harvest settings on yield.

### Model Implementation

Each day, SWAT+ calculates the stresses on each growing plant from water, temperature, nitrogen, phosphorus, and excess soil water (poor aeration). Salinity is added when salts are simulated. The stresses reduce the day's potential biomass increase. Usually the most limiting one sets the reduction, although salinity can instead be applied as a further reduction on top of the others.

A basin setting in [codes.bsn](../../../introduction-1/basin-1/codes.bsn/nostress.md) can switch off all growth stresses, or only the nitrogen and phosphorus stresses. It does not switch off the effect of water deficits on the harvest index.

SWAT+ also keeps a running total of stress days for each plant, for water, temperature, nitrogen, phosphorus, and aeration. The totals are reported with harvest and kill operations in the management output, and they start again when the plant is planted or killed.

SWAT+ has no setting that forces a plant to reach a target biomass.

### Changes from SWAT 2009

- Aeration and salinity stresses are added to the water, temperature, nitrogen, and phosphorus stresses.
- The biomass target override is not available. See [Biomass Override](actual-growth/biomass-override.md).

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. Chapter 5:3, pp. 346–353. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=372)
