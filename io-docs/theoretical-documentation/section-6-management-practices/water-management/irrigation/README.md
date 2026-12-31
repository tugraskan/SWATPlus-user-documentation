# Irrigation

Irrigation adds water to a field when rain does not supply enough. It supports plant growth, can wash salts out of the soil, and keeps water standing in rice fields. It also changes the water balance of the watershed, because the water may be taken from a stream, reservoir, or aquifer.

Not all of the water reaches the soil. Some is lost, for example by evaporation, and some can run off the field. The irrigation efficiency and the runoff ratio describe these two parts. The rest enters the soil or, on a flooded field, the standing water.

This section covers:

* [Manual Application of Irrigation](manual-application-of-irrigation.md): applications set by date or heat units, and how the water is divided.
* [Auto-Application of Irrigation](auto-application-of-irrigation.md): applications triggered by conditions such as plant stress, dry soil, or shallow standing water.

Two related topics are covered elsewhere:

* [Paddy Irrigation, Puddling and Weirs](../../general-management/paddy-operations.md) describes how rice fields are refilled to a target depth.
* [Water Allocation Balance and Conveyance Losses](../water-allocation-balance.md) describes how water is shared among users and lost on the way.

### Model Implementation

Irrigation can be started in three ways:

| Started by | Set in | Source of the water |
| --- | --- | --- |
| Schedule, by date or heat units | [management.sch](../../../../introduction-1/landuse-and-management/management.sch/README.md) | Not taken from a source in the watershed, except when rice fields are refilled to a target depth |
| Decision table, when its conditions are met | [lum.dtl](../../../../introduction-1/decision-tables/lum.dtl/README.md) | A channel, reservoir, or aquifer, or an unlimited source |
| Water allocation, for a group of fields | [place_of_use.wro](../../../../introduction-1/water-allocation/place_of_use.wro/README.md) and [water_hru_irr.wal](../../../../introduction-1/water-allocation/water_hru_irr.wal/README.md) | The points of diversion linked to the fields |

* The efficiency and runoff ratio come from [irr.ops](../../../../introduction-1/management-practices/irr.ops/README.md). A schedule also takes the amount from this file. For a decision table, the action decides whether the amount comes from the table or from this file.
* A decision table that takes water from a channel, reservoir, or aquifer applies it only if the source holds more than the full amount. Otherwise, no water is applied.
* With water allocation, each field has a decision table that sets its demand. A field is irrigated only if enough of the delivered water is left to meet that demand.

### Changes from SWAT 2009

* Scheduled irrigation is not limited by the water in a source. SWAT 2009 took it from a reach, reservoir, aquifer, or a source outside the watershed.
* If a source holds too little water, a decision table applies none. SWAT 2009 applied the water that was available.
* Decision tables replace the automatic irrigation operation.
* The minimum streamflow, maximum daily removal, and fraction of streamflow that limited withdrawals from a reach are replaced by the limits in water allocation.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:2.1, Table 6:2-1, pp. 375–376. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=402)
* Sánchez-Gómez, A., J. G. Arnold, K. Bieger, N. Čerkasova, N. B. Sammons, S. Martínez-Pérez, and E. Molina-Navarro. (2025). Modelling water management using SWAT+: Application of reservoirs release tables and the new water allocation module in a highly managed river basin. *Water Resources Management*, 39, 2357–2399. [DOI](https://doi.org/10.1007/s11269-024-04071-9)
