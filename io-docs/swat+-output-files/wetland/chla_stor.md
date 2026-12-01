---
description: "Stored chlorophyll a"
---

# chla_stor

**Code reference:** `wet(j)%chla` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L38)).

Chlorophyll a left in standing water after production (set to total volume times `1.e-6` kg/m³ when total phosphorus exceeds `1.e-4`) and outflow export (or cleared when remaining volume is below `1.e-6` m³). Each reporting period writes the current stored mass snapshot. [Nutrient block details](README.md#what-the-nutrient-blocks-include).

**Unit:** kg.

The writer uses the current storage snapshot in each of the four periods. [Reporting periods](README.md#how-to-read-the-reporting-periods)

[Back to the output table](README.md).
