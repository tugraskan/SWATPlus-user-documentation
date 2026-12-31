# Chapter 2:2 Evapotranspiration

Evapotranspiration is a collective term that includes all processes by which water at the earth's surface is converted to water vapor. It includes evaporation of rainfall intercepted by the plant canopy, plant transpiration, snow sublimation, evaporation from the soil, and evaporation from ponded water in wetlands and paddies (see [2:2.3.4 Evaporation from Ponded Water](2-2.3-actual-evapotranspiration/2-2.3.4-evaporation-from-ponded-water.md)).

Evapotranspiration is the primary mechanism by which water is removed from a watershed. Roughly 62% of the precipitation that falls on the continents is evapotranspired. Evapotranspiration exceeds runoff in most river basins and on all continents except Antarctica (Dingman, 1994).

The difference between precipitation and evapotranspiration is the water available for human use and management. An accurate estimation of evapotranspiration is critical in the assessment of water resources and the impact of climate and land use change on those resources. This chapter covers:

* [2:2.1 Canopy Storage](2-2.1-canopy-storage.md)
* [2:2.2 Potential Evapotranspiration](2-2.2-potential-evapotranspiration/README.md)
* [2:2.3 Actual Evapotranspiration](2-2.3-actual-evapotranspiration/README.md)

### Model Implementation

For standard hydrologic response units (HRUs), SWAT+ runs canopy rainfall interception only when the Green & Ampt infiltration method is enabled via [gampt](../../../introduction-1/basin-1/codes.bsn/gampt.md) in codes.bsn (curve-number runs lump interception into initial abstractions). Each day, SWAT+ selects the potential evapotranspiration method—Priestley–Taylor (default), Penman–Monteith, Hargreaves, or externally read daily values—using [pet](../../../introduction-1/basin-1/codes.bsn/pet.md) in codes.bsn and scales the estimate by the HRU potential evapotranspiration coefficient. It then partitions atmospheric demand sequentially across intercepted canopy water, snowpack sublimation, ponded wetland or paddy water, and soil-layer evaporation. Actual plant transpiration is computed later during daily plant-community growth and combined with canopy evaporation and total snow, ponded-water, and soil evaporation to obtain total daily HRU actual evapotranspiration. Simplified HRUs ([hru-lte.hru](../../../introduction-1/hydrologic-response-units/hru-lte.hru/README.md)) bypass the standard routines and compute either Hargreaves or Priestley–Taylor potential evapotranspiration with actual evapotranspiration scaled linearly by soil water relative to available water capacity.

### Changes from SWAT 2009

* Reorganizes potential and actual evapotranspiration into separate daily steps and adds ponded wetland and paddy evaporation directly inside the HRU actual evapotranspiration step.
* Dispatches potential evapotranspiration across four options (Priestley–Taylor, Penman–Monteith, Hargreaves, or imported daily values) through a single basin-wide switch.
* Retains separate canopy interception exclusively under the Green & Ampt infiltration option.
* Adds a simplified Hargreaves or Priestley–Taylor evapotranspiration path with linear soil-water scaling for simplified HRUs.

### Related literature

* Dingman, S. L. (1994). *Physical Hydrology*. Prentice-Hall, Inc., Englewood Cliffs, NJ.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 2, Chapter 2 (Evapotranspiration), pp. 123–145. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=146)
