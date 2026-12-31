# Modification of Biomass Calculation for Trees

With annuals and perennials, the plants are able to reach full maturity within a single calendar year. With trees, a number of years are needed for a plant to transition from a seedling to a sapling to a fully developed tree. The parameters in the plant growth database related to radiation-use efficiency represent the annual growth for a fully developed tree. Heat units to maturity are also used to simulate growth within a single year, defining for trees and perennials the period within a year bounded by the development of buds at the beginning of the annual growing season and the maturation of plant seeds at the end of the growing season.

To simulate the smaller amount of biomass accumulation seen in seedlings and saplings, SWAT+ limits the leaf area of a young tree according to its age relative to the number of years for the tree species to reach full development. A smaller leaf area intercepts less radiation and so produces less biomass. SWAT+ does not set a separate limit on the biomass a young tree can accumulate in a year.

### Model Implementation

Trees are simulated as perennial plants.

* The years to full development of each species are set by [years to maturity](../../../../../introduction-1/databases/plants.plt/yrs_mat.md), and the age at the start of the simulation by [the fraction of that period already completed](../../../../../introduction-1/landuse-and-management/plant.ini/yrs_init.md). The age increases by one at the end of each year, up to full development, and returns to one when the plant is killed.
* The maximum leaf area increases with age, at a rate set by the [tree leaf area coefficient](../../../../../introduction-1/databases/plants.plt/bm_tree_acc.md). See [Canopy Cover and Height](../canopy-cover-and-height.md).
* At the end of each year, aboveground biomass above the species' [maximum biomass](../../../../../introduction-1/databases/plants.plt/bm_tree_max.md) is partly moved to residue, along with the same share of the roots. This applies to any plant type.
<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **More than the excess biomass is removed:** The amount removed at the end of the year is the excess multiplied by one plus the [die-off fraction](../../../../../introduction-1/databases/plants.plt/bm_dieoff.md), which is twice the excess with the default of 1.0. Nothing is removed if that amount is as large as the aboveground biomass (from source reading).

</details>

### Changes from SWAT 2009

* The annual biomass limit for young trees (SWAT 2009 equation 5:2.1.9) is not used.
* Maximum stand biomass is applied as a removal at the end of each year.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:2.1.1.2, Equation 5:2.1.9, pp. 320–321. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=346)
