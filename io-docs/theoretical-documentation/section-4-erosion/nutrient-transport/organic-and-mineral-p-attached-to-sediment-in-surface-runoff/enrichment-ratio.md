# Enrichment Ratio

The enrichment ratio is defined as the ratio of the concentration of phosphorus transported with the sediment to the concentration of phosphorus in the soil surface layer. Eroded sediment is enriched because runoff carries fine clay particles more easily than coarser particles, and most of the phosphorus attached to soil is on the finer particles.

SWAT+ calculates an enrichment ratio for each storm event, or allows the user to define an enrichment ratio for phosphorus attached to sediment that is used for all storms during the simulation. The calculated ratio follows a relationship described by Menzel (1980), in which the enrichment ratio is logarithmically related to sediment concentration. Phosphorus uses the same calculated ratio as organic nitrogen, and the equations are on the [Organic N Enrichment Ratio](../organic-n-in-surface-runoff/enrichment-ratio.md) page (Equations 4:2.2.3 and 4:2.2.4).

### Model Implementation

SWAT+ calculates one enrichment ratio a day for each hydrologic response unit (HRU), and it cannot exceed 3. A value of [orgp\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgp_enrich.md) in [hydrology.hyd](../../../../introduction-1/hydrology/hydrology.hyd/README.md) greater than 0.001 replaces the calculated ratio every day, and the limit of 3 does not apply to it. A value of 0 keeps the calculated ratio.

The ratio applies to organic, active mineral, and stable mineral phosphorus alike. The [Organic & Mineral P Attached to Sediment in Surface Runoff](README.md) page shows how it is used.

### Changes from SWAT 2009

* The equations are the same (SWAT 2009 Eqs. 4:2.4.3–4:2.4.4). The upper limit of 3 is not described in the SWAT 2009 report.

### Related literature

* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A field scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.4.1, Eqs. 4:2.4.3–4:2.4.4, pp. 274–275. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=299)
