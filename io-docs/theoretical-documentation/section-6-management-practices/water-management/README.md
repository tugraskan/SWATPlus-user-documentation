# Water Management

Accurately reproducing water management practices is one of the most important and complex parts of setting up a watershed simulation. Because water management alters the hydrologic balance directly, SWAT+ represents the objects where water is withdrawn, stored, applied, or returned.

This chapter covers:

* [Irrigation](irrigation/README.md) — [manual application of irrigation](irrigation/manual-application-of-irrigation.md) and [auto-application of irrigation](irrigation/auto-application-of-irrigation.md) triggered by moisture or stress conditions.
* [Impounded/Depressional Areas](impounded-depressional-areas.md) — ponded fields, potholes, and managed depressions that store water above the soil surface and exchange water through seepage and controlled outlets.
* [Water Transfer](water-transfer.md) — moving water between watershed spatial objects, including diversions and return flows.
* [Point Source Loadings](point-source-loadings.md) — prescribed water and constituent inflows entering connected watershed objects.
* [Water Allocation Balance and Conveyance Losses](water-allocation-balance.md) — linking points of diversion, places of use, conveyance losses, compensation for unmet demand, and return-flow receivers.

Subsurface [Tile Drainage](../../section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md) equations are documented under Section 2 (Soil Water), while drainage installation and operational controls appear under [Structural Practices and Drainage Water Management](../conservation-practices/structural-practices.md).

### Model Implementation

Each simulation day, SWAT+ executes scheduled irrigation and paddy operations from [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md) alongside conditional irrigation-demand rules from [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md). Ponded fields and wetlands add applied irrigation and rainfall to surface storage and compute seepage into the soil profile or groundwater system. Object-based water allocation uses [point_of_diver.wro](../../../introduction-1/water-allocation/point_of_diver.wro/README.md) and [place_of_use.wro](../../../introduction-1/water-allocation/place_of_use.wro/README.md) to withdraw water from linked sources, apply daily limits and compensation checks, deliver water to places of use, and route return flows. Prescribed point-source inflows enter through [recall.rec](../../../introduction-1/point-sources-and-inlets/recall.rec/README.md) records attached to spatial objects (with subdaily, daily, monthly, or yearly time series routed during simulation). Specific formulas, implementation details, and known source-code discrepancies are documented on the individual pages linked above.

### Changes from SWAT 2009

* Replaces legacy subbasin and reservoir monthly consumptive water-use inputs with object-based water allocation connecting points of diversion, places of use, conveyance losses, and return flows.
* Adds conditional decision-table irrigation rules alongside scheduled irrigation applications and dedicated paddy ponding refills.
* Moves subsurface tile drainage equations to Section 2 (Soil Water).

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 6:2, p. 374. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=401)
* Sánchez-Gómez, A., J. G. Arnold, K. Bieger, N. Čerkasova, N. B. Sammons, S. Martínez-Pérez, and E. Molina-Navarro. (2025). Modelling water management using SWAT+: Application of reservoirs release tables and the new water allocation module in a highly managed river basin. *Water Resources Management*, 39, 2357–2399. [DOI](https://doi.org/10.1007/s11269-024-04071-9)
