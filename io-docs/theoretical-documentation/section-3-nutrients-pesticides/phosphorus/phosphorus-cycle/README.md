# Phosphorus Cycle

The three major forms of phosphorus in mineral soils are organic phosphorus associated with humus, insoluble forms of mineral phosphorus, and plant-available phosphorus in soil solution. Phosphorus may be added to the soil by fertilizer, manure or residue application. Phosphorus is removed from the soil by plant uptake and erosion. Figure 3:2-1 shows the major components of the phosphorus cycle.

![Figure 3:2-1: Phosphorus cycle.](../../../../.gitbook/assets/ph1.jpg)

Unlike nitrogen which is highly mobile, phosphorus solubility is limited in most environments. Phosphorus combines with other ions to form a number of insoluble compounds that precipitate out of solution. These characteristics contribute to a build-up of phosphorus near the soil surface that is readily available for transport in surface runoff. Sharpley and Syers (1979) observed that surface runoff is the primary mechanism by which phosphorus is exported from most catchments.

SWAT+ monitors six different pools of phosphorus in the soil (Figure 3:2-2). Three pools are inorganic forms of phosphorus while the other three pools are organic forms of phosphorus. Fresh organic P is associated with crop residue and microbial biomass while the active and stable organic P pools are associated with the soil humus. The organic phosphorus associated with humus is partitioned into two pools to account for the variation in availability of humic substances to mineralization. Soil inorganic P is divided into solution, active, and stable pools. The solution pool is in rapid equilibrium (several days or weeks) with the active pool. The active pool is in slow equilibrium with the stable pool.

![Figure 3:2-2: Soil phosphorus pools.](../../../../.gitbook/assets/ph2.jpg)

The six-pool description above applies to the static-carbon option. With the Century-based carbon option, organic phosphorus is instead carried in the coupled carbon, nitrogen and phosphorus pools (metabolic and structural litter, microbial biomass, slow and passive humus) described in [Carbon](../../carbon/README.md); the three inorganic phosphorus pools are the same in both options. Initial pool sizes are described in [Initialization of Soil Phosphorus Levels](initialization-of-soil-phosphorus-levels.md).

### Source Code Implementation

**Classification: Modified.** The inorganic pools are carried per layer in a mineral phosphorus structure declared at [`organic_mineral_mass_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L90):

```fortran
        type (mineral_phosphorus), dimension(:), allocatable :: mp  !       |mineral p humus pool dimensioned by layer
```

The structure holds water-soluble (`wsol`), labile (`lab`, the solution pool), active (`act`) and stable (`sta`) mineral P in kg/ha ([`organic_mineral_mass_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/organic_mineral_mass_module.f90#L65-L70)). Organic phosphorus is stored in the humus pools `hact`/`hsta` (static carbon) or the Century pools, and fresh residue phosphorus in the per-plant residue pools `pl` and `rsd_tot`, whose declarations are owned by [3:1.1](../../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/README.md).

### Changes from SWAT 2009

* SWAT 2009 used one fresh organic P pool and two humic pools per layer. SWAT+ keeps the six-pool description for the static-carbon option and adds the Century-based pools as an alternative.
* Soil phosphorus pools are stored in kg/ha per layer in derived types rather than in separate per-layer arrays.

### Related literature

* Neitsch et al. (2011), Section 3:2, introduce the phosphorus cycle and its six pools (Figures 3:2-1 and 3:2-2).
* Sharpley and Syers (1979) describe surface runoff as the primary export pathway of phosphorus.
