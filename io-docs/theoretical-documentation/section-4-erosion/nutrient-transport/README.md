# Nutrient Transport

The transport of nutrients from land areas into streams and water bodies is a natural consequence of soil weathering, runoff, and erosion, while excessive nutrient export accelerates downstream eutrophication and degrades water quality. SWAT+ routes dissolved and sediment-attached forms of nitrogen and phosphorus from each hydrologic response unit (HRU) into surface runoff, lateral subsurface flow, tile drainage, and soil percolation.

Dissolved and sediment-bound upland nutrient transport processes are detailed across the pages in this chapter:

* [Nitrate Movement](nitrate-movement.md): Mobile-water nitrate mixing with anion exclusion across surface runoff, lateral flow, tile drainage, and profile leaching.
* [Organic N in Surface Runoff](organic-n-in-surface-runoff/README.md): Sediment-attached organic N loading (static humus mode and coupled CENTURY/SWAT-C organic C and N transport) and the [CREAMS Enrichment Ratio](organic-n-in-surface-runoff/enrichment-ratio.md).
* [Soluble Phosphorus Movement](soluble-phosphorus-movement.md): Surface-layer soluble P runoff partitioning plus subsurface leaching and tile P transport.
* [Organic and Mineral P Attached to Sediment](organic-and-mineral-p-attached-to-sediment-in-surface-runoff/README.md): Sediment-bound humic, manure, active mineral, and stable mineral P loss and its [Enrichment Ratio override](organic-and-mineral-p-attached-to-sediment-in-surface-runoff/enrichment-ratio.md).
* [Nutrient Lag in Surface Runoff and Lateral Flow](nutrient-lag-in-surface-runoff-and-lateral-flow.md): Storage-and-release lag routing for HRU runoff and subsurface nutrient loads.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Dissolved nitrate movement | 4:2.1.1–4:2.1.6 | Direct (`nut_nlch`). Computes surface runoff, tile, lateral flow, and bottom-layer leaching; see [Nitrate Movement](nitrate-movement.md). |
| Organic N and C transport | 4:2.2.1–4:2.2.2 | Dual-mode (`nut_orgn` for static carbon; `nut_orgnc2` for dynamic carbon); see [Organic N in Surface Runoff](organic-n-in-surface-runoff/README.md). |
| Soluble P movement | 4:2.3.1 | Direct (`nut_solp`). Computes surface runoff, profile percolation, and tile P loss; see [Soluble Phosphorus Movement](soluble-phosphorus-movement.md). |
| Sediment-bound P transport | 4:2.4.1–4:2.4.2 | Direct (`nut_psed`). Partitions attached P across organic, active mineral, and stable mineral pools; see [Organic and Mineral P Attached to Sediment](organic-and-mineral-p-attached-to-sediment-in-surface-runoff/README.md). |
| Surface and subsurface lag | 4:2.5.1–4:2.5.5 | Direct (`stor_surfstor` and `swr_substor`). Holds back and releases daily nutrient loads; see [Nutrient Lag in Surface Runoff and Lateral Flow](nutrient-lag-in-surface-runoff-and-lateral-flow.md). |

This chapter overview owns the daily HRU lag-routing dispatch that releases upland sediment and nutrient loads to downstream objects. Individual transport equations are owned by the process pages above, while the daily calls to individual transport routines inside HRU control are in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L545-L546) (nitrate), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L562-L563) (soluble phosphorus), and [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L530-L537) (organic nitrogen and carbon). After upland detachment and chemical transport complete for the day, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L601-L605) invokes surface and subsurface lag storage:

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L601-L605)

```fortran
        !! lag nutrients and sediment in surface runoff
        call stor_surfstor

        !! lag subsurface flow and nitrate in subsurface flow
        call swr_substor
```

### Changes from SWAT 2009

SWAT+ preserves the nitrate, soluble P, and sediment-bound N and P loading framework while adding coupled organic carbon and nitrogen transport (`nut_orgnc2`), explicit profile P percolation and tile P loss (`nut_solp`), multi-layer tile nitrate withdrawal (`nut_nlch`), and two-way gridded groundwater-soil nutrient exchange when `gwflow` is active.

### Related literature

* McElroy, A. D., S. Y. Chiu, J. W. Nebgen, A. Aleti, and F. W. Bennett. (1976). *Loading functions for assessment of water pollution from nonpoint sources*. Environmental Protection Technology Series, EPA 600/2-76-151.
* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A field scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Sharpley, A. N., C. Gray, C. A. Jones, and C. V. Cole. (1984). A simplified soil and plant phosphorus model: II. Prediction of labile, organic, and sorbed P amounts. *Soil Science Society of America Journal*, 48(4), 805–809.
* Williams, J. R., and R. W. Hann. (1978). *Optimal operation of large agricultural watersheds with water quality constraints*. Texas Water Resources Institute, Technical Report No. 96.
* Zhang, X., R. C. Izaurralde, J. G. Arnold, J. R. Williams, and R. Srinivasan. (2013). Modifying the Soil and Water Assessment Tool to simulate cropland carbon flux: model development and initial evaluation. *Science of the Total Environment*, 463–464, 810–822. [DOI](https://doi.org/10.1016/j.scitotenv.2013.06.056)
