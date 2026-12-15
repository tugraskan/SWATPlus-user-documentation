---
description: "Stored sediment-associated phosphorus"
---

# sedp_stor

**Code reference:** `wet(j)%sedp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L37)).

Sediment-associated phosphorus left in standing water after inflow additions, soil seepage, settling, outflow export, and any soil saturation-excess return from `swr_satexcess` (or cleared when remaining volume is below `1.e-6` m³). Each reporting period writes the current stored mass snapshot. [Nutrient block details](README.md#what-the-nutrient-blocks-include), [Soil saturation excess](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/swr_satexcess.f90#L95-L111).

**Unit:** kg P.

The writer uses the current storage snapshot in each of the four periods. [Reporting periods](README.md#how-to-read-the-reporting-periods)

[Back to the output table](README.md).
