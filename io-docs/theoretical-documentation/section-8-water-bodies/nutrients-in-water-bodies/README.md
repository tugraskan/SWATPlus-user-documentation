# Nutrients in Water Bodies

SWAT+ incorporates a simple empirical model to simulate nutrient loss and retention in water bodies. For detailed lake water quality studies, external distributed models such as WASP are typically used.

Reservoirs and HRU wetland, pond, and paddy surface stores share the same completely mixed water-body nutrient model. Incoming nutrients are distributed instantaneously throughout the stored water volume, reduced by seasonal and temperature-adjusted settling, and exported proportionally with outflow.

- [Nutrient Transformations](nutrient-transformations.md) describes the completely mixed assumption, seasonal settling rates, and temperature-adjusted nutrient removal.
- [Total Balance](total-balance.md) describes the daily water-body nutrient mass balance combining inflow, settling, and outflow.
- [Eutrophication](eutrophication/README.md) describes how SWAT+ treats chlorophyll-a and water clarity relative to legacy trophic-state correlations.

### Model Implementation

Reservoirs and HRU wetland, pond, and paddy stores share one daily nutrient routine using parameters from [nutrients.res](../../../introduction-1/reservoirs/nutrients.res/README.md). Each day, SWAT+ mixes stored and incoming nutrient masses, removes nitrogen and phosphorus with seasonal, temperature-adjusted annual loss-rate coefficients when concentrations exceed minimum thresholds, and exports nutrients proportionally with outflow. Two input columns historically labeled for chlorophyll-a and Secchi depth instead supply soluble nitrogen and phosphorus loss rates, and the empirical chlorophyll-a and Secchi-depth correlations are inactive. For wetlands, the weather-station lookup for temperature adjustment currently uses the HRU number rather than the object number.

### Changes from SWAT 2009

- SWAT 2009 defined identical nutrient routines for ponds, wetlands, and reservoirs (excluding potholes) using area-normalized apparent settling velocities and empirical phosphorus–chlorophyll-a and Secchi-depth correlations.
- SWAT+ shares a single nutrient routine between reservoirs and HRU wetland, pond, and paddy stores.
- Area-based apparent settling velocities are replaced by seasonal, temperature-adjusted fractional removal rates with minimum concentration thresholds, and chlorophyll-a is estimated directly from nutrient pools rather than the legacy empirical correlations.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 8:3, p. 539. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=568)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
