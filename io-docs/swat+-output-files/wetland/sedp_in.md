---
description: "Incoming sediment-associated phosphorus"
---

# sedp_in

**Code reference:** `wet_in_d(j)%sedp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L37)).

Routed sediment-associated phosphorus in the daily inflow record. This can include routed HRU surface/tile runon (added unscaled in kg/ha from per-area `hin_sur` and `hin_til`) and linked-channel floodplain overbank inflow. [Nutrient block details](README.md#what-the-nutrient-blocks-include).

**Unit:** kg P.

Monthly and yearly rows sum daily masses (omitting a final partial month from yearly totals). The average-annual row divides the accumulated yearly mass by `time%yrs_prt`. [Reporting periods](README.md#how-to-read-the-reporting-periods)

[Back to the output table](README.md).
