# 3:1.1 Nitrogen Cycle in the Soil

The three major forms of nitrogen in mineral soils are organic nitrogen associated with humus, mineral forms of nitrogen held by soil colloids, and mineral forms of nitrogen in solution. Nitrogen may be added to the soil by fertilizer, manure or residue application, fixation by symbiotic or nonsymbiotic bacteria, and rain. Nitrogen is removed from the soil by plant uptake, leaching, volatilization, denitrification, and erosion. Figure 3:1-1 shows the major components of the nitrogen cycle.

![Figure 3:1-1: The nitrogen cycle.](../../../../.gitbook/assets/nit2.jpg)

Figure 3:1-1 is a general picture of the cycle. SWAT+ does not keep a separate nitrite pool or simulate ammonium fixation by clay, and the only biological fixation it simulates is by legumes.

Nitrogen is considered to be an extremely reactive element. The highly reactive nature of nitrogen results from its ability to exist in a number of valence states. The valence state or oxidation state describes the number of electrons orbiting the nucleus of the nitrogen atom relative to the number present in an electronically neutral atom. The valence state will be positive as the atom loses electrons and will be negative as the atom gains electrons. Examples of nitrogen in different valence states are:

| State | Oxidation Number | Formula | Compound |
| --- | --- | --- | --- |
| most oxidized | +5 | $\text{NO}_{3}^{-}$ | nitrate |
| | +4 | $\text{NO}_{2}$ | nitrogen dioxide |
| | +3 | $\text{NO}_{2}^{-}$ | nitrite |
| | +2 | $\text{NO}$ | nitrogen monoxide (gas) |
| | +1 | $\text{N}_{2}\text{O}$ | nitrous oxide (laughing gas) |
| | 0 | $\text{N}_{2}$ | $\text{N}_{2}$ gas or elemental $\text{N}$ |
| | -1 | $\text{NH}_{2}\text{OH}$ | hydroxylamine |
| | -2 | $\text{N}_{2}\text{H}_{4}$ | hydrazine |
| most reduced | -3 | $\text{NH}_{3}$ or $\text{NH}_{4}^{+}$ | ammonia gas or ammonium |

The ability of nitrogen to vary its valence state makes it a highly mobile element. Predicting the movement of nitrogen between the different pools in the soil is critical to the successful management of this element in the environment.

In its default static-carbon configuration, SWAT+ monitors five different pools of nitrogen in the soil (Figure 3:1-2). Two pools are inorganic forms of nitrogen, $\text{NH}_{4}^{+}$ and $\text{NO}_{3}^{-}$, while the other three pools are organic forms of nitrogen. Fresh organic N is associated with crop residue and microbial biomass, whereas the active and stable organic N pools are associated with soil humus. The organic nitrogen associated with humus is partitioned into two pools to account for the variation in availability of humic substances to mineralization. When coupled carbon–nitrogen cycling is enabled, soil organic matter and residue nitrogen are instead distributed across structural, metabolic, microbial, slow humus, and passive humus pools (described in [Carbon](../../carbon/README.md)).

![Figure 3:1-2: SWAT+ soil nitrogen pools in the static-carbon setting and the processes that move nitrogen in and out of them.](../../../../.gitbook/assets/Figure_3-1-2.svg)

Initial concentrations and pool partitioning are described in [Initialization of Soil Nitrogen Levels](3-1.1.1-initialization-of-soil-nitrogen-levels.md).

### Model Implementation

SWAT+ keeps these pools separately for every soil layer of each hydrologic response unit (HRU). Fresh residue, both on the soil surface and in the soil layers, is kept separately for each plant in the community.

In the static-carbon setting, organic nitrogen in fertilizer is split between the fresh residue pool and the active humus pool. For manure, only the active humus share reaches a pool that is used; the rest is currently not passed to the residue pool.

### Changes from SWAT 2009

* Fresh residue nitrogen is stored for each plant, instead of as one combined pool.
* A coupled multi-pool carbon-nitrogen model is available alongside the five-pool nitrogen model.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:1.1, pp. 183–184. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=207)
