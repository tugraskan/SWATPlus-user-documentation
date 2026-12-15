---
description: "Stored nitrite"
---

# no2_stor

**Code reference:** `wet(j)%no2` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L42)).

Nitrite left in standing water after inflow additions, settling, and outflow export (or cleared when remaining volume is below `1.e-6` m³). Each reporting period writes the current stored mass snapshot. [Nutrient block details](README.md#what-the-nutrient-blocks-include).

**Unit:** kg N.

The writer uses the current storage snapshot in each of the four periods. [Reporting periods](README.md#how-to-read-the-reporting-periods)

[Back to the output table](README.md).
