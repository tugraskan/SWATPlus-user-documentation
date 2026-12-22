# Section 5: Land Cover/Plant

The plant growth component of SWAT+ is derived from the EPIC crop growth model. Phenological development is driven by accumulated heat units or temperature/moisture triggers, potential daily biomass accumulation follows Monteith's radiation-use efficiency approach, and daily growth can be constrained by temperature, water, aeration, nitrogen, phosphorus, or optional salinity stress. Unlike simplified single-crop formulations, SWAT+ simulates a multi-species plant community within each HRU with dedicated leaf, stem, seed/fruit, and root mass pools, while omitting detailed root-architecture mechanics and micronutrient toxicity responses.

Section 5 is organized into three chapters matching the daily HRU plant execution sequence:

- [Chapter 5:1: Growth Cycle](growth-cycle/README.md) — dormancy, heat-unit accumulation, and phenological leaf/canopy stages.
- [Chapter 5:2: Potential Growth](optimal-growth/README.md) — radiation interception, potential biomass, root/leaf/seed growth, soil water uptake, nutrient uptake, nitrogen fixation, and crop yield.
- [Chapter 5:3: Actual Growth](actual-growth/README.md) — daily environmental growth stresses, growth scaling, and harvested grain/tuber/residue adjustments.

### Changes from SWAT 2009

SWAT 2009 tracked a single land cover per HRU. SWAT+ replaces that state with a community of plants, each carrying its own heat units, stresses, and leaf, stem, seed, and root mass pools. It adds soil aeration and optional salinity as growth constraints and partitions seed and tuber mass daily rather than at harvest.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Williams, J.R., C.A. Jones and P.T. Dyke. 1984. A modeling approach to determining the relationship between erosion and soil productivity. Trans. ASAE 27(1):129-144.
