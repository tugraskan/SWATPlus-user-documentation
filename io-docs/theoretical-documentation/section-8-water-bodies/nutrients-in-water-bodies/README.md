# Nutrients in Water Bodies

SWAT+ incorporates a simple empirical model to simulate nutrient loss and retention in water bodies. For detailed lake water quality studies, external distributed models such as WASP are typically used.

Reservoirs and HRU wetland, pond, and paddy surface stores share the same completely mixed water-body nutrient model. Incoming nutrients are distributed instantaneously throughout the stored water volume, reduced by seasonal and temperature-adjusted settling, and exported proportionally with outflow.

- [Nutrient Transformations](nutrient-transformations.md) describes the completely mixed assumption, seasonal settling rates, and temperature-adjusted nutrient removal.
- [Total Balance](total-balance.md) describes the daily water-body nutrient mass balance combining inflow, settling, and outflow.
- [Eutrophication](eutrophication/README.md) describes how SWAT+ treats chlorophyll-a and water clarity relative to legacy trophic-state correlations.

### Changes from SWAT 2009

SWAT 2009 defined identical nutrient routines for ponds, wetlands, and reservoirs (excluding potholes) using area-normalized apparent settling velocities and empirical phosphorus–chlorophyll-a and Secchi-depth correlations. SWAT+ shares a single nutrient routine between reservoirs and HRU wetland, pond, and paddy stores, replaces area-based settling with concentration-threshold and temperature-adjusted fractional removal, and leaves the legacy empirical chlorophyll-a and Secchi-depth correlations inactive.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 8:3. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=568)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
