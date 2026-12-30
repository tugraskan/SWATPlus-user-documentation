# Phosphorus Cycle

The three major forms of phosphorus in mineral soils are organic phosphorus associated with humus, insoluble forms of mineral phosphorus, and plant-available phosphorus in soil solution. Phosphorus may be added to the soil by fertilizer, manure, or residue application. Phosphorus is removed from the soil by plant uptake and erosion, and in dissolved form by moving water. Figure 3:2-1 shows the major components of the phosphorus cycle.

![Figure 3:2-1: Phosphorus cycle.](../../../../.gitbook/assets/ph1.jpg)

Unlike nitrogen, which is highly mobile, phosphorus solubility is limited in most environments. Phosphorus combines with other ions to form a number of insoluble compounds that precipitate out of solution. These characteristics contribute to a buildup of phosphorus near the soil surface that is readily available for transport in surface runoff. Sharpley and Syers (1979) observed that surface runoff is the primary mechanism by which phosphorus is exported from most catchments.

In its default static-carbon configuration, SWAT+ monitors six different pools of phosphorus in the soil (Figure 3:2-2). Three pools are inorganic forms of phosphorus while the other three pools are organic forms of phosphorus. Fresh organic P is associated with crop residue and microbial biomass while the active and stable organic P pools are associated with soil humus. The organic phosphorus associated with humus is partitioned into two pools to account for the variation in availability of humic substances to mineralization. Soil inorganic P is divided into solution (labile), active, and stable pools. The solution pool is in rapid equilibrium (several days or weeks) with the active pool. The active pool is in slow equilibrium with the stable pool.

![Figure 3:2-2: Soil phosphorus pools.](../../../../.gitbook/assets/ph2.jpg)

With the Century-based carbon option enabled, organic phosphorus is instead carried in coupled carbon, nitrogen, and phosphorus pools (metabolic and structural litter, microbial biomass, and slow and passive humus) described in [Carbon](../../carbon/README.md); the three inorganic phosphorus pools are the same in both options. Initial pool sizes are described in [Initialization of Soil Phosphorus Levels](initialization-of-soil-phosphorus-levels.md).

### Model Implementation

SWAT+ keeps these pools separately for every soil layer of each hydrologic response unit (HRU), in kilograms of phosphorus per hectare. Fresh residue phosphorus is kept for each plant in the community.

With static carbon, [humus phosphorus is mineralized](../mineralization-and-decomposition-immobilization/humus-mineralization.md) from the stable organic pool rather than the active pool shown in Figure 3:2-2, and no phosphorus moves between the active and stable organic pools.

### Changes from SWAT 2009

* The six-pool description is kept for the static-carbon option, and coupled carbon-nitrogen-phosphorus pools are available as an alternative.
* Fresh residue phosphorus is stored per plant.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:2.1, pp. 207–208. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=231)
* Sharpley, A. N., and J. K. Syers. (1979). Phosphorus inputs into a stream draining an agricultural watershed: II. Amounts and relative significance of runoff types. *Water, Air, and Soil Pollution*, 11, 417–428.
