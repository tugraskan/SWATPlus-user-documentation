---
description: "Stored nitrate nitrogen"
---

# no3_stor

**Code reference:** `wet(j)%no3` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L38)).

Nitrate left in standing water after inflow additions, soil seepage, settling, outflow export, and any soil saturation-excess return from `swr_satexcess`. Each reporting period writes the current stored mass snapshot. [Nutrient block details](README.md#what-the-nutrient-blocks-include), [Soil saturation excess](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/swr_satexcess.f90#L95-L111).

**Unit:** kg N.

The writer uses the current storage snapshot in each of the four periods.

[Back to the output table](README.md).
