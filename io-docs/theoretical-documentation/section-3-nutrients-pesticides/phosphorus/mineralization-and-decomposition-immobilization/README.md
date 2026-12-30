# Mineralization & Decomposition / Immobilization

Decomposition is the breakdown of fresh organic residue into simpler organic components. Mineralization is the microbial conversion of organic, plant-unavailable phosphorus to inorganic, plant-available phosphorus. Immobilization is the microbial conversion of plant-available inorganic soil phosphorus to plant-unavailable organic phosphorus.

The phosphorus mineralization algorithms in SWAT+ are net mineralization algorithms: immobilization is not calculated as a separate flux, and residue that is poor in nitrogen or phosphorus simply decomposes more slowly. The algorithms developed by Jones et al. (1984) are similar in structure to the nitrogen mineralization algorithms. Two sources are considered: the fresh organic P pool associated with crop residue and microbial biomass, and the organic P pool associated with soil humus. Mineralization and decomposition occur only if the temperature of the soil layer is above $0\,^\circ\text{C}$.

Mineralization and decomposition depend on soil temperature and water availability. The nutrient cycling temperature factor $\gamma_{\text{tmp},ly}$, the water factor $\gamma_{\text{sw},ly}$, and their combined factor $\gamma_{\text{csf},ly}$ are shared with nitrogen and are defined, with their bounds, on the [nitrogen mineralization overview](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/README.md); they are not repeated here.

In the static-carbon configuration, phosphorus mineralization is split across two pages:

* [Humus Mineralization](humus-mineralization.md) — phosphorus released from the humic organic pool, scaled to humus nitrogen mineralization.
* [Residue Decomposition & Mineralization](residue-decomposition-and-mineralization.md) — phosphorus released from decomposing fresh residue, divided between the labile pool and a humic organic pool.

The residue C:N and C:P ratios and the decay rate constant are owned by the [nitrogen residue page](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md). When the coupled Century-based carbon model is active, these pathways are replaced by the [Carbon](../../carbon/README.md) routines.

### Model Implementation

With static carbon, SWAT+ calculates phosphorus mineralization each day together with nitrogen mineralization, using the same temperature and water factors. It does this for every soil layer of each hydrologic response unit (HRU). Humus phosphorus is mineralized from the stable organic pool, not the active organic pool.

### Changes from SWAT 2009

* One combined temperature and water factor serves both nitrogen and phosphorus, and its soil-water part differs from the SWAT 2009 ratio (see the [nitrogen mineralization overview](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/README.md)).

### Related literature

* Jones, C. A., C. V. Cole, A. N. Sharpley, and J. R. Williams. (1984). A simplified soil and plant phosphorus model. I. Documentation. *Soil Science Society of America Journal*, 48, 800–805.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:2.2, Eqs. 3:2.2.1–3:2.2.2, pp. 210–211. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=234)
