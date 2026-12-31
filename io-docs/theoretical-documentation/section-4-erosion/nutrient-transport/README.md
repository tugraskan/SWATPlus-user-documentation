# Nutrient Transport

The transport of nutrients from land areas into streams and water bodies is a normal result of soil weathering and erosion processes. However, excessive loading of nutrients into streams and water bodies accelerates eutrophication and can render the water unfit for human consumption. This chapter reviews the algorithms governing movement of mineral and organic forms of nitrogen and phosphorus from land areas to the stream network.

Dissolved and sediment-bound upland nutrient transport processes are covered across the pages in this chapter:

* [Nitrate Movement](nitrate-movement.md) — mobile-water nitrate mixing with anion exclusion across surface runoff, tile drainage, lateral flow, and percolation.
* [Organic N in Surface Runoff](organic-n-in-surface-runoff/README.md) — sediment-attached organic nitrogen transport (static humus mode and coupled carbon-nitrogen mode) and its [Enrichment Ratio](organic-n-in-surface-runoff/enrichment-ratio.md).
* [Soluble Phosphorus Movement](soluble-phosphorus-movement.md) — surface-layer soluble phosphorus runoff partitioning, profile percolation, and tile phosphorus transport.
* [Organic & Mineral P Attached to Sediment in Surface Runoff](organic-and-mineral-p-attached-to-sediment-in-surface-runoff/README.md) — sediment-bound organic, active mineral, and stable mineral phosphorus transport and its [Enrichment Ratio](organic-and-mineral-p-attached-to-sediment-in-surface-runoff/enrichment-ratio.md).
* [Nutrient Lag in Surface Runoff and Lateral Flow](nutrient-lag-in-surface-runoff-and-lateral-flow.md) — storage-and-release lag routing for surface runoff and subsurface nutrient loads.

### Model Implementation

Each simulation day within a hydrologic response unit (HRU), SWAT+ evaluates sediment-attached organic nitrogen and phosphorus transport on days with positive surface runoff, peak runoff rate, and effective precipitation. Depending on the selected carbon-cycling option, SWAT+ runs either the static-carbon organic nitrogen routine or the coupled carbon and organic nitrogen routine. It then simulates dissolved nitrate extraction across surface runoff, tile drainage, lateral subsurface flow, and soil percolation, followed by soluble phosphorus extraction in surface runoff, soil percolation, and tile drainage. After lateral-flow sediment additions, SWAT+ passes surface nutrient loads through surface storage lag and passes lateral and tile nitrate loads through subsurface storage lag before packing outflows into the HRU hydrographs.

Specific implementation details, parameter constraints, and known source-code discrepancies are documented on the individual process pages linked above.

### Changes from SWAT 2009

* Adds a coupled organic carbon and nitrogen surface-runoff transport option alongside the static-carbon organic nitrogen formulation.
* Adds explicit subsurface tile-drainage transport pathways for nitrate and labile phosphorus, and adds soil-profile percolation for soluble phosphorus.
* Passes tile drainage flow and nitrate through subsurface storage lag alongside lateral subsurface flow and nitrate.

### Related literature

* McElroy, A. D., S. Y. Chiu, J. W. Nebgen, A. Aleti, and F. W. Bennett. (1976). *Loading Functions for Assessment of Water Pollution from Nonpoint Sources*. Environmental Protection Technology Series, EPA 600/2-76-151.
* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A Field Scale Model for Chemicals, Runoff, and Erosion from Agricultural Management Systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2, p. 268. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=293)
* Sharpley, A. N., C. Gray, C. A. Jones, and C. V. Cole. (1984). A simplified soil and plant phosphorus model: II. Prediction of labile, organic, and sorbed P amounts. *Soil Science Society of America Journal*, 48(4), 805–809.
* Williams, J. R., and R. W. Hann. (1978). *Optimal Operation of Large Agricultural Watersheds with Water Quality Constraints*. Texas Water Resources Institute, Technical Report No. 96.
* Zhang, X., R. C. Izaurralde, J. G. Arnold, J. R. Williams, and R. Srinivasan. (2013). Modifying the Soil and Water Assessment Tool to simulate cropland carbon flux: model development and initial evaluation. *Science of the Total Environment*, 463–464, 810–822. [DOI](https://doi.org/10.1016/j.scitotenv.2013.06.056)
