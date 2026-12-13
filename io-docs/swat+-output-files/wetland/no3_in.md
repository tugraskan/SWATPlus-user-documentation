---
description: "Incoming nitrate nitrogen"
---

# no3_in

**Code reference:** `wet_in_d(j)%no3` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L38)).

Routed nitrate in the daily inflow record. This can include HRU surface/tile runon (added unscaled in kg/ha from per-area `hin_sur` and `hin_til`), linked-channel floodplain input, and GWFlow nitrate. Irrigation nitrate is added directly to standing water and does not enter this column. [Nutrient block details](README.md#what-the-nutrient-blocks-include).

**Unit:** kg N.

Monthly and yearly rows sum daily masses (omitting a final partial month from yearly totals). The average-annual row divides the accumulated yearly mass by `time%yrs_prt`. [Reporting periods](README.md#how-to-read-the-reporting-periods)

[Back to the output table](README.md).
