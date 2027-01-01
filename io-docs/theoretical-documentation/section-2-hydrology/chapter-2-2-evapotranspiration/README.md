# Chapter 2:2 Evapotranspiration

Evapotranspiration is a collective term that includes all processes by which water at the earth's surface is converted to water vapor. It includes evaporation of rainfall intercepted by the plant canopy, plant transpiration, snow sublimation, evaporation from the soil, and evaporation from ponded water in wetlands and paddies.

Evapotranspiration is the primary mechanism by which water is removed from a watershed. Roughly 62% of the precipitation that falls on the continents is evapotranspired. Evapotranspiration exceeds runoff in most river basins and on all continents except Antarctica (Dingman, 1994).

The difference between precipitation and evapotranspiration is the water available for human use and management. An accurate estimation of evapotranspiration is critical in the assessment of water resources and the impact of climate and land use change on those resources. This chapter covers:

* [2:2.1 Canopy Storage](2-2.1-canopy-storage.md)
* [2:2.2 Potential Evapotranspiration](2-2.2-potential-evapotranspiration/README.md)
* [2:2.3 Actual Evapotranspiration](2-2.3-actual-evapotranspiration/README.md)

### Model Implementation

Each day, SWAT+ calculates evapotranspiration for every standard hydrologic response unit (HRU) in three steps:

1. **Potential evapotranspiration** is the most water that the weather could evaporate that day. The [pet](../../../introduction-1/basin-1/codes.bsn/pet.md) setting in [codes.bsn](../../../introduction-1/basin-1/codes.bsn/README.md) selects the Priestley–Taylor (default), Penman–Monteith or Hargreaves method. The result is multiplied by a coefficient set for each HRU, [pet\_co](../../../introduction-1/hydrology/hydrology.hyd/harg_pet.md) in hydrology.hyd. A fourth setting is for daily values from a file; read [2:2.2.4](2-2.2-potential-evapotranspiration/2-2.2.4-reading-measured-or-estimated-pet.md) before using it.
2. **Evaporation** removes water held on the plant canopy first. It then takes water from the snowpack, from ponded water in a wetland or paddy, and from the soil, in that order.
3. **Transpiration** is calculated later in the day, when plants take up water from the soil. It is added to evaporation to give the day's actual evapotranspiration.

Rain caught by the canopy is tracked separately only when the [gampt](../../../introduction-1/basin-1/codes.bsn/gampt.md) setting in codes.bsn selects the Green & Ampt method. The curve number method already includes it in the initial abstractions.

Simplified HRUs, described in [hru-lte.hru](../../../introduction-1/hydrologic-response-units/hru-lte.hru/README.md), use a shorter calculation. The [pet\_flag](../../../introduction-1/hydrologic-response-units/hru-lte.hru/pet_flag.md) setting selects Hargreaves or Priestley–Taylor. Actual evapotranspiration then depends on how wet the soil is and whether plants are growing.

### Changes from SWAT 2009

* Potential evapotranspiration from any method can be adjusted with a coefficient for each HRU.
* Ponded water in a wetland or paddy evaporates as part of the HRU's own daily evapotranspiration.
* Several plants can grow together in one HRU and share the transpiration demand.
* Simplified HRUs use a shorter evapotranspiration calculation.

### Related literature

* Dingman, S. L. (1994). *Physical Hydrology*. Prentice-Hall, Inc., Englewood Cliffs, NJ.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 2, Chapter 2 (Evapotranspiration), pp. 123–143. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=146)
