# Nutrient Transport

The transport of nutrients from land areas into streams and water bodies is a normal result of soil weathering and erosion processes. However, excessive loading of nutrients into streams and water bodies will accelerate eutrophication and render the water unfit for human consumption. This chapter reviews the algorithms governing movement of mineral and organic forms of nitrogen and phosphorus from land areas to the stream network.

This chapter covers:

* [Nitrate Movement](nitrate-movement.md): nitrate carried by surface runoff, lateral flow, tile flow, and percolation.
* [Organic N in Surface Runoff](organic-n-in-surface-runoff/README.md): organic nitrogen attached to sediment, and its [enrichment ratio](organic-n-in-surface-runoff/enrichment-ratio.md).
* [Organic Carbon Losses](organic-n-in-surface-runoff/organic-carbon-losses.md): organic carbon lost with sediment and water when the dynamic carbon model is used.
* [Soluble Phosphorus Movement](soluble-phosphorus-movement.md): phosphorus dissolved in surface runoff, percolation, and tile flow.
* [Organic & Mineral P Attached to Sediment in Surface Runoff](organic-and-mineral-p-attached-to-sediment-in-surface-runoff/README.md): phosphorus attached to sediment, and its [enrichment ratio](organic-and-mineral-p-attached-to-sediment-in-surface-runoff/enrichment-ratio.md).
* [Nutrient Lag in Surface Runoff and Lateral Flow](nutrient-lag-in-surface-runoff-and-lateral-flow.md): storage and delayed release of nutrient loads.

### Model Implementation

SWAT+ calculates these loads daily for each hydrologic response unit (HRU). Nitrogen and phosphorus attached to sediment are calculated only on days with surface runoff. Ammonium and nitrite are not carried from the land.

* The share of dissolved nutrients that moves with water is set in [parameters.bsn](../../../introduction-1/basin-1/parameters.bsn/README.md) with [n\_perc](../../../introduction-1/basin-1/parameters.bsn/n_perc.md) and [nperco\_lchtile](../../../introduction-1/basin-1/parameters.bsn/nperco_lchtile.md) for nitrate, and [p\_perc](../../../introduction-1/basin-1/parameters.bsn/p_perc.md) and [p\_soil](../../../introduction-1/basin-1/parameters.bsn/p_soil.md) for phosphorus.
* The [carbon](../../../introduction-1/basin-1/codes.bsn/carbon.md) setting in [codes.bsn](../../../introduction-1/basin-1/codes.bsn/README.md) selects how organic nitrogen attached to sediment is calculated.
* Enrichment ratios are calculated for each day unless the user enters fixed values in [hydrology.hyd](../../../introduction-1/hydrology/hydrology.hyd/README.md).
* Nutrient loads in surface runoff are lagged with the runoff. Nitrate in lateral and tile flow is lagged with that flow.

### Changes from SWAT 2009

* Tile flow carries nitrate and soluble phosphorus.
* Soluble phosphorus can percolate through the whole soil profile, instead of only out of the top 10 mm.
* Organic nitrogen attached to sediment can be calculated together with organic carbon when the dynamic carbon model is selected.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2, p. 268. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=293)
