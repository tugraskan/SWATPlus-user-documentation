# Growth Cycle

The growth cycle of a plant is controlled by plant attributes summarized in the plant growth database and by the timing of management operations. This chapter reviews the heat unit theory used to regulate the growth cycle of plants, plant dormancy, and the types of plants that are distinguished. [Chapter 6:1](../../section-6-management-practices/general-management/README.md) focuses on the impact of user inputs in management operations on the growth and development of plants.

The pages of this chapter cover:

* [Heat Units](heat-units/README.md), including [Heat Unit Scheduling](heat-units/heat-unit-scheduling.md)
* [Dormancy](dormancy.md)
* [Plant Types](plant-types.md)

### Model Implementation

SWAT+ follows the growth cycle of each plant in an HRU's plant community separately.

* [plant.ini](../../../introduction-1/landuse-and-management/plant.ini/README.md) sets whether a plant is already growing when the simulation starts. Plants are then planted, harvested, and killed by operations in [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md) or by decision tables in [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md).
* Scheduled operations can be timed by calendar date or by heat unit fraction.
* While a plant is growing and not dormant, it accumulates heat units each day that the mean air temperature is above its base temperature, given in [plants.plt](../../../introduction-1/databases/plants.plt/README.md).
* Short day lengths can put temperature-triggered perennials and cool-season annuals into dormancy. Moisture-triggered plants instead have their growth restarted by rainy-season rules.
* At the end of each year, a plant whose aboveground biomass exceeds the maximum set for its species loses biomass to residue.

### Changes from SWAT 2009

* Each plant in a community has its own heat units and dormancy status.
* Operations can also be triggered by decision tables.
* Each species has a temperature or moisture growth trigger, set separately from its plant type.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5, Chapter 1 introduction, p. 304. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=330)
