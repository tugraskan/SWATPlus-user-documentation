# General Management

Management operations control the plant growth cycle, the timing of fertilizer and pesticide applications, soil disturbance, and the removal of plant biomass. They affect when plants have access to water and nutrients, how much cover protects the soil surface, and what material is available for transport in surface runoff and subsurface flow.

Several plant species can grow together in one hydrologic response unit (HRU) as a plant community, such as crops and weeds, trees and grasses, or grasses and shrubs on rangeland. The plants draw on the same soil water and nutrients, and an operation can apply to one plant or to the whole community.

This chapter covers:

* [Planting/Beginning of Growing Season](planting-beginning-of-growing-season.md): starting growth from seed or transplants.
* [Harvest Operation](harvest-operation.md): removing biomass without killing the plant.
* [Grazing Operation](grazing-operation.md): daily biomass intake and manure deposition.
* [Harvest & Kill Operation](harvest-and-kill-operation.md): harvesting yield and ending growth.
* [Kill/End of Growing Season](kill-end-of-growing-season.md): ending growth and converting biomass to residue.
* [Tillage](tillage/README.md): mechanical mixing of soil and residue, and [Biological Mixing](tillage/biological-mixing.md).
* [Fertilizer Application](fertilizer-application.md): fertilizer and manure additions.
* [Auto-Application of Fertilizer](auto-application-of-fertilizer.md): applications triggered by decision tables.
* [Pesticide Application](pesticide-application.md): applications to foliage and soil.
* [Burn Operation](burn-operation.md): removal of humus, residue, and aboveground biomass by fire.
* [Paddy Irrigation, Puddling and Weirs](paddy-operations.md): water and soil operations in ponded rice fields.

### Model Implementation

Operations come from two sources, both checked daily in each HRU:

* **Schedules** in [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md) list operations in order. Each is triggered by its calendar date or when accumulated heat units pass a set fraction (see [Heat Unit Scheduling](../../section-5-land-cover-plant/growth-cycle/heat-units/heat-unit-scheduling.md)). Only the next operation is checked, so one that is not triggered holds back those after it. The list repeats after the last operation.
* **Decision tables** in [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md) trigger operations when conditions such as soil water, plant stress, growth stage, or date are met.

A skip entry pauses the schedule until the yearly reset, on December 31 in the Northern Hemisphere and around June 30 in the Southern Hemisphere. Decision tables are still checked during the pause.

### Changes from SWAT 2009

* Decision tables replace the automatic fertilizer operation and can trigger most other operations.
* Plants in a community can be planted while others are growing. SWAT 2009 ignored a planting operation until the existing land cover was killed.
* The continuous fertilizer operation is removed. Repeated applications use individual operations or decision tables.
* Paddy irrigation, puddling, and weir operations are added.

### Related literature

* Arnold, J. G., K. Bieger, M. J. White, R. Srinivasan, J. D. Dunbar, and P. M. Allen. (2018). Use of decision tables to simulate management in SWAT+. *Water*, 10(6), 713. [DOI](https://doi.org/10.3390/w10060713)
* Bieger, K., J. G. Arnold, H. Rathjens, M. J. White, D. D. Bosch, P. M. Allen, M. Volk, and R. Srinivasan. (2017). Introduction to SWAT+, a completely restructured version of the Soil and Water Assessment Tool. *Journal of the American Water Resources Association*, 53(1), 115–130. [DOI](https://doi.org/10.1111/1752-1688.12482)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 6:1, p. 355. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=382)
