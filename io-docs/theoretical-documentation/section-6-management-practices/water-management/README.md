# Water Management

SWAT+ represents water management at the objects where water is withdrawn, stored, applied, or returned. [Irrigation](irrigation/README.md) adds water to a hydrologic response unit (HRU) on a schedule or in response to a decision rule. [Water allocation](water-allocation-balance.md) connects points of diversion to places of use and return-flow receivers, linking water transfers and consumptive use to the watershed water balance.

Water demand, delivery, and storage are tracked as volumes, while fields are managed in depths. One millimeter of water over one hectare is 10 cubic meters.

Paddies and other managed depressions can hold water above the soil. Irrigation and rainfall add to surface storage, and seepage from that store supplies the soil profile. Point-source inflows enter as prescribed water and constituent loads at a connected watershed object. [Tile drainage](../../section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md) removes water below the land surface and is covered under Soil Water.

### Changes from SWAT 2009

SWAT 2009 §6:2 described consumptive withdrawals using subbasin .wus files and consumptive-use entries in reservoir .res files. SWAT+ retired those controls in favor of [water allocation](water-allocation-balance.md). The tile drainage discussion moved from the water-management chapter to [Soil Water](../../section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Sánchez-Gómez, A., J.G. Arnold, K. Bieger, N. Čerkasova, N.B. Sammons, S. Martínez-Pérez, and E. Molina-Navarro. 2025. Modelling water management using SWAT+: Application of reservoirs release tables and the new water allocation module in a highly managed river basin. _Water Resources Management_ 39:2357–2399. [doi:10.1007/s11269-024-04071-9](https://doi.org/10.1007/s11269-024-04071-9).
