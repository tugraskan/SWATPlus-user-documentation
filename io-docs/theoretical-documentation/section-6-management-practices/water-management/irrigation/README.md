# Irrigation

Irrigation supplements precipitation on a hydrologic response unit (HRU) when natural water supply does not meet crop or ponding requirements. SWAT+ supports fixed scheduled applications, conditional applications triggered by plant water stress or soil water deficit, continuous paddy ponding refills, and irrigation delivered through object-based water allocation.

Irrigation water can be supplied from a channel, a reservoir, an aquifer, or an unlimited external source, depending on the irrigation pathway selected. On an unponded HRU, applied water enters soil water routing directly; on a wetland or paddy HRU, applied water first enters aboveground ponded storage and replenishes the soil profile through seepage.

This subsection covers:

* [Manual Application of Irrigation](manual-application-of-irrigation.md) — fixed-depth scheduled irrigation, efficiency, surface runoff partitioning, and ponded-field nitrate loading.
* [Auto-Application of Irrigation](auto-application-of-irrigation.md) — decision-table irrigation triggered by plant water stress, soil water deficit, or ponding depth.

Continuous paddy ponding refills (triggered below 90% of target ponding depth after deducting daily precipitation) are covered under [Paddy Irrigation, Puddling and Weirs](../../general-management/paddy-operations.md), and diversion/delivery accounting is covered under [Water Allocation Balance and Conveyance Losses](../water-allocation-balance.md).

### Model Implementation

SWAT+ evaluates scheduled irrigation entries from [management.sch](../../../../introduction-1/landuse-and-management/management.sch/README.md) alongside conditional irrigation rules from [lum.dtl](../../../../introduction-1/decision-tables/lum.dtl/README.md). Direct conditional withdrawals from channels, reservoirs, or aquifers require available source storage to exceed the full event demand, with no partial delivery. When irrigation is linked to water allocation through [place_of_use.wro](../../../../introduction-1/water-allocation/place_of_use.wro/README.md), each HRU's decision table is evaluated against both the daily place-of-use rate limit and the remaining delivered volume.

The current source code contains suspected discrepancies affecting irrigation supply checks and continuous paddy refills (recorded in the model-issues log): water-allocation delivery runs the HRU decision table before checking the daily rate limit, so a failed limit check can skip the cleanup that clears applied irrigation; continuous paddy refill clears irrigation efficiency daily without reloading it and mixes cubic-meter demand with millimeter aquifer storage. Specific formulas and source details appear on the child and related pages linked above.

### Changes from SWAT 2009

* Replaces fixed management-file source codes and legacy stream-diversion controls with watershed object references, decision-table rules, and object-based water allocation.
* Uses full-event storage tests in direct conditional and water-allocation irrigation branches instead of applying whatever smaller volume remains in a source.
* Adds continuous paddy ponding refills alongside manual and automatic upland irrigation.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:2.1, Table 6:2-1, pp. 375–376. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=402)
* Sánchez-Gómez, A., J. G. Arnold, K. Bieger, N. Čerkasova, N. B. Sammons, S. Martínez-Pérez, and E. Molina-Navarro. (2025). Modelling water management using SWAT+: Application of reservoirs release tables and the new water allocation module in a highly managed river basin. *Water Resources Management*, 39, 2357–2399. [DOI](https://doi.org/10.1007/s11269-024-04071-9)
