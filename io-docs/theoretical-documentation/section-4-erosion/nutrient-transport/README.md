# Nutrient Transport

The transport of nutrients from land areas into streams and water bodies is a natural consequence of soil weathering, runoff, and erosion, while excessive nutrient export accelerates downstream eutrophication and degrades water quality. SWAT+ routes dissolved and sediment-attached forms of nitrogen and phosphorus from each hydrologic response unit (HRU) into surface runoff, lateral subsurface flow, tile drainage, and soil percolation.

Dissolved and sediment-bound upland nutrient transport processes are detailed across the pages in this chapter:

* [Nitrate Movement](nitrate-movement.md): Mobile-water nitrate mixing with anion exclusion across surface runoff, lateral flow, tile drainage, and profile leaching.
* [Organic N in Surface Runoff](organic-n-in-surface-runoff/README.md): Sediment-attached organic N loading (static humus mode and coupled CENTURY/SWAT-C organic C and N transport) and the [CREAMS Enrichment Ratio](organic-n-in-surface-runoff/enrichment-ratio.md).
* [Soluble Phosphorus Movement](soluble-phosphorus-movement.md): Surface-layer soluble P runoff partitioning plus subsurface leaching and tile P transport.
* [Organic and Mineral P Attached to Sediment](organic-and-mineral-p-attached-to-sediment-in-surface-runoff/README.md): Sediment-bound humic, manure, active mineral, and stable mineral P loss and its [Enrichment Ratio override](organic-and-mineral-p-attached-to-sediment-in-surface-runoff/enrichment-ratio.md).
* [Nutrient Lag in Surface Runoff and Lateral Flow](nutrient-lag-in-surface-runoff-and-lateral-flow.md): Storage-and-release lag routing for HRU runoff and subsurface nutrient loads.

### Source Code Implementation

**Classification: Overview.** This chapter overview owns the daily HRU lag-routing dispatch that releases upland sediment and nutrient loads to downstream objects. Individual transport equations are owned by the process pages above, while the daily calls to individual transport routines inside HRU control are linked from their owning pages in Section 3 ([3:1.8](../../section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.8-leaching.md), [Phosphorus Leaching](../../section-3-nutrients-pesticides/phosphorus/leaching.md), and [Carbon Changes](../../section-3-nutrients-pesticides/carbon/changes-from-previous-version.md)).

| Pathway | Relationship to current SWAT+ code |
| --- | --- |
| Dissolved nitrate movement | Direct (`nut_nlch`). Computes surface runoff, tile, lateral flow, and bottom-layer leaching; see [Nitrate Movement](nitrate-movement.md). |
| Organic N & C transport | Dual-mode (`nut_orgn` for static carbon; `nut_orgnc2` for CENTURY/SWAT-C); see [Organic N in Surface Runoff](organic-n-in-surface-runoff/README.md). |
| Soluble P movement | Direct (`nut_solp`). Computes surface runoff, profile percolation, and tile P loss; see [Soluble Phosphorus Movement](soluble-phosphorus-movement.md). |
| Sediment-bound P transport | Direct (`nut_psed`). Partitions attached P across organic, active mineral, and stable mineral pools; see [Sediment P](organic-and-mineral-p-attached-to-sediment-in-surface-runoff/README.md). |
| Surface & subsurface lag | Direct (`stor_surfstor` and `swr_substor`). Holds back and releases daily nutrient loads; see [Nutrient Lag](nutrient-lag-in-surface-runoff-and-lateral-flow.md). |

After upland detachment and chemical transport complete for the day, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L601-L605) invokes surface and subsurface lag storage:

```fortran
        !! lag nutrients and sediment in surface runoff
        call stor_surfstor

        !! lag subsurface flow and nitrate in subsurface flow
        call swr_substor
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Surface lag routing | `stor_surfstor` | Owned by [Sediment Lag](../sediment/sediment-lag-in-surface-runoff.md) and [Nutrient Lag](nutrient-lag-in-surface-runoff-and-lateral-flow.md) |
| Subsurface lag routing | `swr_substor` | Owned by [Lateral Flow Lag](../../section-2-hydrology/chapter-2-3-soil-water/2-3.5-lateral-flow/2-3.5.1-lateral-flow-lag.md) |

### Related literature

McElroy et al. (1976), Williams and Hann (1978), Menzel (1980), Sharpley et al. (1984), and Neitsch et al. (2011) establish the loading, enrichment, and partitioning equations used across SWAT upland nutrient transport; Zhang et al. (2013) extend sediment and water transport to organic carbon and nitrogen under dynamic CENTURY cycling.

### Changes from SWAT 2009

SWAT+ preserves the nitrate, soluble P, and sediment-bound N/P loading framework while adding CENTURY/SWAT-C organic carbon and nitrogen transport (`nut_orgnc2`), explicit profile P percolation and tile P loss (`nut_solp`), multi-layer tile nitrate withdrawal (`nut_nlch`), and two-way gridded groundwater-soil nutrient exchange when `gwflow` is active.
