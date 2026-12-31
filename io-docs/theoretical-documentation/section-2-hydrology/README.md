# Section 2: Hydrology

<figure><img src="../../.gitbook/assets/image (7).png" alt="Four-panel banner illustrating the hydrologic cycle: a mountain stream, a tree-lined river, water droplets on a leaf, and a river canyon"><figcaption></figcaption></figure>

Hydrology controls how precipitation is partitioned at the land surface, stored in the soil and underground, returned to the atmosphere, and delivered to streams and water bodies. In SWAT+, the land phase of the hydrologic cycle tracks water across interconnected [spatial objects](../../introduction/basin/spatial-objects.md) rather than a subbasin-reach hierarchy.

At the field scale, the daily soil-profile water balance tracks changes in soil water content from precipitation, surface runoff, evapotranspiration, percolation and bypass flow leaving the bottom of the soil profile, and return flow. Across the watershed, soil-profile drainage recharges separate aquifer or gridded groundwater objects (or other downstream objects), while daily runoff yield from a standard hydrologic response unit (HRU) combines lagged surface runoff, lagged lateral subsurface flow, and tile drainage. Ponded HRUs also track wetland water balances, and incoming landscape run-on, overbank flooding, groundwater-to-soil transfer, saturation excess, and irrigation enter the daily water balance when present.

The four chapters in this section describe each hydrologic subsystem:

* [Chapter 2:1 Surface Runoff](chapter-2-1-surface-runoff/README.md) — SCS curve number, Green & Ampt infiltration, peak runoff rate, surface lag, sub-daily unit hydrographs, and landscape run-on
* [Chapter 2:2 Evapotranspiration](chapter-2-2-evapotranspiration/README.md) — canopy interception, potential evapotranspiration methods, and actual evapotranspiration partitioning
* [Chapter 2:3 Soil Water](chapter-2-3-soil-water/README.md) — soil profile structure, percolation, bypass flow, perched water tables, lateral flow, and tile drainage
* [Chapter 2:4 Groundwater](chapter-2-4-groundwater/README.md) — one-dimensional shallow and deep aquifer objects and gridded two-dimensional groundwater flow

### Model Implementation

Each simulation day, SWAT+ steps through watershed land-phase and groundwater calculations by spatial object type as declared in [object.cnt](../../introduction-1/simulation-settings/object.cnt/README.md): standard HRUs ([hru-data.hru](../../introduction-1/hydrologic-response-units/hru-data.hru/README.md)), simplified HRU-LTEs ([hru-lte.hru](../../introduction-1/hydrologic-response-units/hru-lte.hru/README.md)), routing units, one-dimensional aquifers without a two-dimensional definition ([aquifer.aqu](../../introduction-1/aquifers/aquifer.aqu/README.md)), or gridded two-dimensional groundwater cells ([cells.gw](../../introduction-1/gwflow/cells.gw/README.md)) when enabled by the [gwflow](../../introduction-1/basin-1/codes.bsn/gwflow.md) setting in codes.bsn. For standard HRUs, SWAT+ routes water yield (lagged surface runoff, lateral flow, and tile drainage, constrained to be nonnegative) separately from percolation leaving the soil profile, and simulates ponded HRUs using [wetland.wet](../../introduction-1/wetlands/wetland.wet/README.md). A known code issue causes the separate wetland-outflow term added before surface runoff lag to be overwritten by surface lag and the final water-yield sum; however, for wetland HRUs, ponded outflow also enters surface runoff before lagging, while residual surface ponding on non-wetland HRUs does not.

### Changes from SWAT 2009

* SWAT 2009's subbasin-HRU hierarchy is replaced by interconnected spatial objects, including standard HRUs, simplified HRU-LTEs, routing units, one-dimensional aquifers, and optional gridded two-dimensional groundwater cells.
* Soil-profile percolation is exported as a separate recharge flow (or passed directly to the gridded groundwater module) rather than being handled inside the same subbasin unit as surface runoff and lateral flow.
* Additional daily HRU water-balance components—wetland storage and evaporation, landscape surface and lateral run-on, overbank flooding, groundwater-to-soil transfer, saturation excess, and irrigation—are tracked alongside the classical balance terms.

### Related literature

* Arnold, J. G., R. Srinivasan, R. S. Muttiah, and J. R. Williams. (1998). Large area hydrologic modeling and assessment: Part I. Model development. *Journal of the American Water Resources Association*, 34(1), 73–89. [DOI](https://doi.org/10.1111/j.1752-1688.1998.tb05961.x)
* Bieger, K., J. G. Arnold, H. Rathjens, M. J. White, D. D. Bosch, P. M. Allen, M. Volk, and R. Srinivasan. (2017). Introduction to SWAT+, a completely restructured version of the Soil and Water Assessment Tool. *Journal of the American Water Resources Association*, 53(1), 115–130. [DOI](https://doi.org/10.1111/1752-1688.12482)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 2 (Hydrology) divider page. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=120)
