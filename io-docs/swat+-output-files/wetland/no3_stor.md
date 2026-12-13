---
description: "Stored nitrate nitrogen"
---

# no3_stor

**Code reference:** `wet(j)%no3` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L38)).

Nitrate left in standing water after inflow additions, soil seepage, settling, outflow export, and any soil saturation-excess return from `swr_satexcess`. Each reporting period writes the current stored mass snapshot. [Nutrient block details](README.md#what-the-nutrient-blocks-include), [Soil saturation excess](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/swr_satexcess.f90#L95-L111).

**Unit:** kg N.

The writer uses the current storage snapshot in each of the four periods.

[Back to the output table](README.md).
