# Section 2: Hydrology

<figure><img src="../../.gitbook/assets/image (7).png" alt="Four-panel banner illustrating the hydrologic cycle: a mountain stream, a tree-lined river, water droplets on a leaf, and a river canyon"><figcaption></figcaption></figure>

Hydrology controls how precipitation is partitioned at the land surface, stored in the soil and underground, returned to the atmosphere, and delivered to streams and water bodies.

The land phase of the hydrologic cycle is based on a daily water balance. Rain, snowmelt, and irrigation either infiltrate the soil or leave as surface runoff. Water held in the soil profile is then lost through evaporation and plant transpiration, lateral flow, tile drainage, and percolation and bypass flow out of the bottom of the profile. The change in soil water content over a day is the difference between these gains and losses. Water that leaves the bottom of the profile recharges groundwater, which can later return to streams as base flow.

The chapters of this section cover:

* [Chapter 2:1 Surface Runoff](chapter-2-1-surface-runoff/README.md): curve number and Green & Ampt runoff volume, peak runoff rate, runoff lag, sub-daily hydrographs, and landscape run-on.
* [Chapter 2:2 Evapotranspiration](chapter-2-2-evapotranspiration/README.md): canopy storage, potential evapotranspiration, and actual evapotranspiration.
* [Chapter 2:3 Soil Water](chapter-2-3-soil-water/README.md): soil structure, percolation, bypass flow, perched water tables, lateral flow, and tile drainage.
* [Chapter 2:4 Groundwater](chapter-2-4-groundwater/README.md): groundwater systems and the aquifer water balance, including recharge, seepage, base flow, revap, and pumping.

### Model Implementation

Each day, SWAT+ calculates its [spatial objects](../../introduction/basin/spatial-objects.md) in the order set by their connections, so an object is calculated after the objects that drain into it.

* A standard hydrologic response unit (HRU), described in [hru-data.hru](../../introduction-1/hydrologic-response-units/hru-data.hru/README.md), calculates the full daily water balance. Its water yield is the sum of surface runoff, lateral flow, and tile drainage, each released after a lag. Percolation is passed on separately as recharge.
* An HRU with a wetland or paddy, assigned in [surf\_stor](../../introduction-1/hydrologic-response-units/hru-data.hru/surf_stor.md) from [wetland.wet](../../introduction-1/wetlands/wetland.wet/README.md), stores water on the surface. Its outflow replaces the usual runoff calculation and is lagged in the same way.
* A simplified HRU, described in [hru-lte.hru](../../introduction-1/hydrologic-response-units/hru-lte.hru/README.md), uses a separate and simpler water balance.
* Groundwater is simulated with one-dimensional aquifers from [aquifer.aqu](../../introduction-1/aquifers/aquifer.aqu/README.md). A two-dimensional grid of groundwater cells replaces them when the [gwflow](../../introduction-1/basin-1/codes.bsn/gwflow.md) setting in [codes.bsn](../../introduction-1/basin-1/codes.bsn/README.md) is on and the river cells are supplied in [chancell.gw](../../introduction-1/gwflow/chancell.gw/README.md).

### Changes from SWAT 2009

* Connected spatial objects replace the fixed hierarchy of subbasins and HRUs.
* Standard HRUs no longer store groundwater. Return flow, which was a term in the SWAT 2009 land-phase water balance, now leaves from separate aquifers or groundwater cells. Simplified HRUs still keep their own groundwater storage.
* An HRU can receive surface runoff and lateral flow from other land areas, and its wetland can receive overbank flow from a channel.
* Simplified HRUs and gridded groundwater are available as options. With gridded groundwater, a high water table can add water to the soil profile.

### Related literature

* Arnold, J. G., R. Srinivasan, R. S. Muttiah, and J. R. Williams. (1998). Large area hydrologic modeling and assessment: Part I. Model development. *Journal of the American Water Resources Association*, 34(1), 73–89. [DOI](https://doi.org/10.1111/j.1752-1688.1998.tb05961.x)
* Bieger, K., J. G. Arnold, H. Rathjens, M. J. White, D. D. Bosch, P. M. Allen, M. Volk, and R. Srinivasan. (2017). Introduction to SWAT+, a completely restructured version of the Soil and Water Assessment Tool. *Journal of the American Water Resources Association*, 53(1), 115–130. [DOI](https://doi.org/10.1111/1752-1688.12482)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 2 introduction (unnumbered divider page). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=120)
