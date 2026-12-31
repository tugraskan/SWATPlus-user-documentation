# Enrichment Ratio

The bacteria enrichment ratio, $\varepsilon_{\text{bact:sed}}$, is defined as the ratio of the concentration of bacteria transported with eroded sediment to the concentration of bacteria attached to soil particles in the surface soil layer.

SWAT+ uses the shared daily storm-event CREAMS enrichment ratio calculated from surface runoff sediment concentration (Menzel, 1980), documented in Equations 4:2.2.6–4:2.2.7 on [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md). Unlike organic nitrogen and phosphorus, bacteria transport has no user-defined HRU enrichment ratio override.

### Model Implementation

Each storm day, SWAT+ evaluates the shared daily CREAMS enrichment ratio once (capped at 3.0) and applies it directly inside the sediment-attached pathogen calculation whenever the enrichment ratio is positive, together with first-layer soil bulk density from [bd](../../../../introduction-1/soils/soils.sol/bd.md) in soils.sol. Because no separate override input is provided for pathogens, every simulated pathogen uses the storm-calculated ratio. For details on the daily enrichment ratio calculation and the surface-layer pathogen depletion order, see [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md) and [Bacteria Attached to Sediment in Surface Runoff](README.md).

### Changes from SWAT 2009

* Shares one daily CREAMS enrichment ratio calculation across organic nitrogen, phosphorus, pesticides, pathogens, and organic carbon rather than defining separate duplicate equations (TR-406 Eqs. 4:4.2.5–4:4.2.6 now cross-reference Eqs. 4:2.2.6–4:2.2.7).
* Moves the legacy soil bulk density input into the SWAT+ soils file (input link given under Model Implementation above).

### Related literature

* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A field scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:4.2.1, Eqs. 4:4.2.5–4:4.2.6, Table 4:4-2, pp. 293–294. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=318)
