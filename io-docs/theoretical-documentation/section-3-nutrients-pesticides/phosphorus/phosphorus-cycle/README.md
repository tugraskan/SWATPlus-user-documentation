# Phosphorus Cycle

The three major forms of phosphorus in mineral soils are organic phosphorus associated with humus, insoluble forms of mineral phosphorus, and plant-available phosphorus in soil solution. Phosphorus may be added to the soil by fertilizer, manure, or residue application. Phosphorus is removed from the soil by plant uptake and erosion. Figure 3:2-1 shows the major components of the phosphorus cycle.

![Figure 3:2-1: Phosphorus cycle.](../../../../.gitbook/assets/ph1.jpg)

Unlike nitrogen, which is highly mobile, phosphorus solubility is limited in most environments. Phosphorus combines with other ions to form a number of insoluble compounds that precipitate out of solution. These characteristics contribute to a buildup of phosphorus near the soil surface that is readily available for transport in surface runoff. Sharpley and Syers (1979) observed that surface runoff is the primary mechanism by which phosphorus is exported from most catchments.

In its default static-carbon configuration, SWAT+ monitors six different pools of phosphorus in the soil (Figure 3:2-2). Three pools are inorganic forms of phosphorus while the other three pools are organic forms of phosphorus. Fresh organic P is associated with crop residue and microbial biomass while the active and stable organic P pools are associated with soil humus. The organic phosphorus associated with humus is partitioned into two pools to account for the variation in availability of humic substances to mineralization. Soil inorganic P is divided into solution (labile), active, and stable pools. The solution pool is in rapid equilibrium (several days or weeks) with the active pool. The active pool is in slow equilibrium with the stable pool.

![Figure 3:2-2: Soil phosphorus pools.](../../../../.gitbook/assets/ph2.jpg)

With the Century-based carbon option enabled, organic phosphorus is instead carried in coupled carbon, nitrogen, and phosphorus pools (metabolic and structural litter, microbial biomass, and slow and passive humus) described in [Carbon](../../carbon/README.md); the three inorganic phosphorus pools are the same in both options. Initial pool sizes are described in [Initialization of Soil Phosphorus Levels](initialization-of-soil-phosphorus-levels.md).

### Changes from SWAT 2009

* SWAT 2009 used one fresh organic P pool and two humic pools per layer. SWAT+ retains the six-pool description for the static-carbon option and adds the coupled Century-based pools as an alternative.
* Soil phosphorus pools are tracked in kilograms of phosphorus per hectare ($\text{kg P}\,\text{ha}^{-1}$) per layer within soil organic and mineral mass structures rather than separate standalone layer arrays.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Sharpley, A. N., and J. K. Syers. (1979). Phosphorus inputs into a stream draining an agricultural watershed: II. Amounts and relative significance of runoff types. *Water, Air, and Soil Pollution*, 11, 417–428.
