# Biomass Override

SWAT 2009 allowed the user to specify a total biomass that the plant would produce each year. When the override was used, the impact of year-to-year variation in growing conditions was ignored: the plant growth factor was always 1.0, and each day's biomass increase became smaller as the plant approached the target.

SWAT+ does not have this option.

### Model Implementation

A planting operation in SWAT+ takes no target biomass, so daily growth always follows the potential growth and stresses described under [Actual Growth](README.md).

The closest setting is the basin switch in [codes.bsn](../../../../introduction-1/basin-1/codes.bsn/nostress.md), which can turn off all growth stresses. It removes the effect of stresses on daily growth, but it applies to every plant in the watershed and does not set a yearly biomass.

### Changes from SWAT 2009

- The biomass target override is removed. This includes SWAT 2009 equation 5:3.2.4 and the target input listed in SWAT 2009 Table 5:3-2.

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. §5:3.2.1, equation 5:3.2.4, pp. 350–351. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=376)
