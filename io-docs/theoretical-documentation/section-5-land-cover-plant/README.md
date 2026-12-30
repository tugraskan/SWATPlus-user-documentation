# Section 5: Land Cover/Plant

<figure><img src="../../.gitbook/assets/image (2).png" alt="Puzzle pieces showing a wooded landscape, a wheat field being harvested, a marsh pond below a hill, and a flowering meadow"><figcaption></figcaption></figure>

The plant growth component of SWAT+ is a simplified version of the EPIC plant growth model. As in EPIC, phenological plant development is based on daily accumulated heat units, potential biomass is based on a method developed by Monteith, a harvest index is used to calculate yield, and plant growth can be inhibited by temperature, water, nitrogen, or phosphorus stress. SWAT+ can also reduce growth because of excess soil water or, when salts are simulated, salinity. Portions of the EPIC plant growth model that were not incorporated into SWAT+ include detailed root growth and micronutrient toxicity responses. Several plant species can grow at the same time in one hydrologic response unit (HRU).

The chapters of this section cover:

* [Chapter 5:1 Growth Cycle](growth-cycle/README.md): heat units, dormancy, and plant types.
* [Chapter 5:2 Optimal Growth](optimal-growth/README.md): potential biomass, canopy and root development, maturity, water and nutrient uptake, and crop yield.
* [Chapter 5:3 Actual Growth](actual-growth/README.md): growth constraints, actual biomass growth, and actual yield.

### Model Implementation

SWAT+ updates plant growth daily for each plant in an HRU's plant community. The community is defined in [plant.ini](../../introduction-1/landuse-and-management/plant.ini/README.md), and the properties of each species come from [plants.plt](../../introduction-1/databases/plants.plt/README.md). Simplified HRUs use a separate, much simpler growth calculation.

* Each plant accumulates its own heat units and has its own leaf, stem, seed, and root mass.
* Plants in a community draw on the same soil water and nutrients. Light interception is calculated for each plant on its own, so one plant does not shade another.
* The most limiting stress reduces the day's potential growth. Salinity applies when salts are listed in [constituents.cs](../../introduction-1/constituents/constituents.cs.md) and salt effects on plants are switched on; it can be set to act as an additional multiplier.
* The [nostress](../../introduction-1/basin-1/codes.bsn/nostress.md) setting in [codes.bsn](../../introduction-1/basin-1/codes.bsn/README.md) can remove the growth reduction from all stresses, or from nitrogen and phosphorus stress only.

### Changes from SWAT 2009

* Several plant species can grow together in one HRU.
* Leaf, stem, seed, and root mass are tracked separately, and seed or tuber mass builds up during the growing season.
* Excess soil water and salinity are added to the growth constraints.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5 introduction. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=329)
* Monteith, J. L. (1977). Climate and the efficiency of crop production in Britain. *Philosophical Transactions of the Royal Society of London, Series B*, 281, 277–329.
* Williams, J. R., C. A. Jones, and P. T. Dyke. (1984). A modeling approach to determining the relationship between erosion and soil productivity. *Transactions of the ASAE*, 27(1), 129–144.
