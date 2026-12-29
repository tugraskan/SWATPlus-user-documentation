# Enrichment Ratio

As runoff flows over the soil surface, part of the water's energy detaches and transports soil particles. Smaller particles weigh less and are more easily transported than coarser particles, so transported sediment has a greater proportion of clay-sized particles than the soil surface layer. Because soil organic carbon associates primarily with colloidal (clay) particles, the sediment load contains a higher concentration of organic carbon than the bulk surface soil layer.

The carbon enrichment ratio, $\varepsilon_{\text{C:sed}}$, is defined as the ratio of the concentration of organic carbon transported with eroded sediment to the concentration in the soil surface layer. SWAT+ uses the shared daily storm-event CREAMS enrichment ratio calculated from surface runoff sediment concentration (Menzel, 1980), documented in Equations 4:2.2.6–4:2.2.7 on [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md).

### Model Implementation

Each storm day, SWAT+ evaluates the shared daily CREAMS enrichment ratio once (capped at 3.0). In static soil carbon mode, the surface-runoff organic carbon calculation applies this ratio directly without any user-defined enrichment ratio override, reading surface-layer organic carbon from [carbon](../../../../introduction-1/soils/soils.sol/carbon.md) in soils.sol (floored at 0.001 percent during initialization). In coupled CENTURY/SWAT-C carbon mode, eroded organic carbon is taken directly from the soil-carbon erosion flux and bypasses the enrichment ratio. For details on the daily enrichment ratio calculation, see [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md), and for the resulting CBOD loading calculation, see [Carbonaceous Biological Oxygen Demand](README.md).

Table 4:5-1: Legacy SWAT input variable pertaining to organic carbon and CBOD in surface runoff, and its SWAT+ equivalent.

| Legacy Variable Name | Definition | SWAT+ Input |
| --- | --- | --- |
| SOL_CBN | Organic carbon in the top 10 mm of soil (percent) | [carbon](../../../../introduction-1/soils/soils.sol/carbon.md) in soils.sol |

### Changes from SWAT 2009

* Shares one daily CREAMS enrichment ratio calculation across organic nitrogen, phosphorus, pesticides, pathogens, and organic carbon rather than defining separate duplicate equations (TR-406 Eqs. 4:5.2.3–4:5.2.4 now cross-reference Eqs. 4:2.2.6–4:2.2.7).
* In coupled CENTURY/SWAT-C carbon mode, obtains eroded organic carbon directly from the coupled carbon erosion flux without applying the enrichment ratio.
* Maps the legacy soil organic carbon input into the SWAT+ soils file (input link given in Table 4:5-1 under Model Implementation above).

### Related literature

* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A field scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:5.2.1, Eqs. 4:5.2.3–4:5.2.4, Table 4:5-1, pp. 300–301. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=325)
