---
description: "Sediment phosphorus entering the reservoir"
---

# sedp_in

**Code reference:** `res_in_d(j)%sedp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L37)).

Sediment phosphorus mass in the routed incoming hydrograph for an operating reservoir (excluding direct allocation returns). [Reported inflow](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_control.f90#L253-L254)

**Unit:** kg.

Monthly and yearly records sum completed months, and average annual divides yearly sums by `time%yrs_prt`. [Individual periods](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_output.f90#L29-L85), [Basin aggregation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_reservoir_output.f90#L23-L98)

[Back to the output table](README.md).
