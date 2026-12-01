---
description: "Outgoing sediment-associated phosphorus"
---

# sedp_out

**Code reference:** `wet_out_d(j)%sedp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L35)).

Sediment-associated phosphorus exported with wetland water release after nutrient settling. The routine skips the export calculation when the remaining wetland volume falls below `1.e-6` m³ (even if the water release is positive) or when total volume or release volume is at or below `1.e-6` m³. [Nutrient block details](README.md#what-the-nutrient-blocks-include).

**Unit:** kg P.

Monthly and yearly rows sum daily masses (omitting a final partial month from yearly totals). The average-annual row divides the accumulated yearly mass by `time%yrs_prt`. [Reporting periods](README.md#how-to-read-the-reporting-periods)

[Back to the output table](README.md).
