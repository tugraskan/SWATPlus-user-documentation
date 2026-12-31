# 2:2.3 Actual Evapotranspiration

Once total potential evapotranspiration is determined, actual evaporation must be calculated. SWAT+ first evaporates any rainfall intercepted by the plant canopy ([2:2.3.1](2-2.3.1-evaporation-of-intercepted-rainfall.md)). Next, SWAT+ calculates the maximum amount of transpiration ([2:2.3.2](2-2.3.2-transpiration.md)) and the maximum amount of sublimation, ponded-water evaporation, and soil evaporation ([2:2.3.3](2-2.3.3-sublimation-and-evaporation-from-the-soil/README.md) and [2:2.3.4](2-2.3.4-evaporation-from-ponded-water.md)) using an approach based on Ritchie (1972).

Evaporative demand remaining after canopy evaporation is satisfied in sequence from snowpack sublimation (when daily mean air temperature is above freezing, 0 °C), standing water in wetlands and paddies (when ponded volume is positive), and soil water down to 500 mm. Unlike earlier conceptual descriptions where snow presence completely prevented soil evaporation, SWAT+ allows soil evaporation on snow-covered days whenever snowpack and ponded water are completely depleted before evaporative demand is exhausted, or when mean air temperature is at or below 0 °C (skipping sublimation). Actual plant transpiration is then computed during plant water uptake (see [5:2.2](../../../section-5-land-cover-plant/optimal-growth/water-uptake-by-plants/README.md)). This section covers:

* [2:2.3.1 Evaporation of Intercepted Rainfall](2-2.3.1-evaporation-of-intercepted-rainfall.md)
* [2:2.3.2 Transpiration](2-2.3.2-transpiration.md)
* [2:2.3.3 Sublimation and Evaporation from the Soil](2-2.3.3-sublimation-and-evaporation-from-the-soil/README.md)
* [2:2.3.4 Evaporation from Ponded Water](2-2.3.4-evaporation-from-ponded-water.md)

### Model Implementation

For standard hydrologic response units (HRUs), SWAT+ always evaporates free water stored on the plant canopy first. (Canopy water is populated only under the Green & Ampt infiltration option selected by [gampt](../../../../introduction-1/basin-1/codes.bsn/gampt.md) in codes.bsn.) Whenever remaining atmospheric demand exceeds 0.000001 mm, SWAT+ determines maximum transpiration (reusing the Penman–Monteith estimate when [pet](../../../../introduction-1/basin-1/codes.bsn/pet.md) in codes.bsn selects that method, or calculating it from community leaf area index otherwise) and maximum soil or ponded-water evaporation, capping non-ponded combined demand. Demand is then withdrawn sequentially from snowpack sublimation (when daily mean air temperature exceeds 0 °C), standing wetland or paddy water (when present), and soil layers down to 500 mm (only when standing water is absent or negligible). The model updates total soil-profile water content, computes actual plant transpiration later during plant-community water uptake, and sums canopy evaporation, actual transpiration, and combined snow, ponded-water, and soil evaporation to obtain daily HRU actual evapotranspiration. Simplified HRUs ([hru-lte.hru](../../../../introduction-1/hydrologic-response-units/hru-lte.hru/README.md)) bypass this sequence and scale potential evapotranspiration linearly by available soil water.

### Changes from SWAT 2009

* Inserts standing wetland and paddy water evaporation between snowpack sublimation and soil-layer evaporation.
* Runs snowpack sublimation only when daily mean air temperature is above 0 °C and allows soil-layer evaporation whenever remaining demand persists and standing water is absent.
* Gates post-canopy partitioning steps on remaining evaporative demand exceeding 0.000001 mm.
* Distributes maximum transpiration across multi-plant communities during plant water uptake and provides a separate linear soil-water path for simplified HRUs.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:2.3, p. 134. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=157)
* Ritchie, J. T. (1972). A model for predicting evaporation from a row crop with incomplete cover. *Water Resources Research*, 8(5), 1204–1213. [DOI](https://doi.org/10.1029/WR008i005p01204)
