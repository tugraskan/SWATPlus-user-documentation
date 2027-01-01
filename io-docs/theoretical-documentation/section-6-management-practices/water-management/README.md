# Water Management

People change the water balance of a watershed when they irrigate fields, hold water on the land, move water between places, use it, or discharge it. These changes can be large, so a simulation of a managed watershed needs to include them. They are also among the more difficult parts of a watershed to describe, because they depend on local practice.

Some of the water that is taken is consumed: it evaporates, or it leaves the watershed. The rest returns to a stream, reservoir, or aquifer, where it can be used again. Water that moves also carries sediment, nutrients, and other substances with it.

This chapter covers:

* [Irrigation](irrigation/README.md): water applied to fields.
  * [Manual Application of Irrigation](irrigation/manual-application-of-irrigation.md): applications set by date or heat units.
  * [Auto-Application of Irrigation](irrigation/auto-application-of-irrigation.md): applications triggered by conditions such as dry soil or plant stress.
* [Impounded/Depressional Areas](impounded-depressional-areas.md): fields and low areas with standing water.
* [Water Transfer](water-transfer.md): moving water from one place in the watershed to another.
* [Point Source Loadings](point-source-loadings.md): water and pollutants from sources such as sewage treatment plants.
* [Water Allocation Balance and Conveyance Losses](water-allocation-balance.md): dividing water among users, and the water consumed, lost on the way, or returned.

Related topics are covered elsewhere:

* [Paddy Irrigation, Puddling and Weirs](../general-management/paddy-operations.md) describes the operations used in rice fields.
* [Tile Drainage](../../section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md) describes the flow of water to drains.
* [Structural Practices and Drainage Water Management](../conservation-practices/structural-practices.md) describes how drains are installed and controlled.

### Model Implementation

* **Irrigation** is started by a schedule in [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md) or by a decision table in [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md). Both are checked daily.
* **Standing water** is simulated on a hydrologic response unit (HRU) that is linked to a record in [wetland.wet](../../../introduction-1/wetlands/wetland.wet/README.md).
* **Water allocation** links points of diversion, where water is taken, to places of use. They are listed in [point_of_diver.wro](../../../introduction-1/water-allocation/point_of_diver.wro/README.md) and [place_of_use.wro](../../../introduction-1/water-allocation/place_of_use.wro/README.md). Each day, water is taken from the sources, up to the limits set by the user, and delivered. Water that is not consumed goes to the points of return.
* **Point sources** are listed in [recall.rec](../../../introduction-1/point-sources-and-inlets/recall.rec/README.md), with daily, monthly, or yearly values. Their water and loads are added to the objects they are connected to.

### Changes from SWAT 2009

* Water allocation replaces the transfer command and the monthly removal of water for consumptive use.
* Decision tables replace the automatic irrigation operation, and can use many conditions other than plant stress and soil water.
* Rice fields can be refilled automatically to a target water depth.
* Point sources can be connected directly to objects such as reservoirs and HRUs. In SWAT 2009, they were added along the channel network.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 6:2, pp. 374–379. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=401)
* Sánchez-Gómez, A., J. G. Arnold, K. Bieger, N. Čerkasova, N. B. Sammons, S. Martínez-Pérez, and E. Molina-Navarro. (2025). Modelling water management using SWAT+: Application of reservoirs release tables and the new water allocation module in a highly managed river basin. *Water Resources Management*, 39, 2357–2399. [DOI](https://doi.org/10.1007/s11269-024-04071-9)
