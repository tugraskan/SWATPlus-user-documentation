---
description: "Sediment phosphorus leaving the reservoir"
---

# sedp_out

**Code reference:** `res_out_d(j)%sedp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L37)).

Sediment phosphorus exported with the computed release (`res_out_d(j)%sedp`). When end-of-day storage is below `1.e-6` m³ or outflow is below `1.e-6` m³, the nutrient routine leaves this field at `0.`. Allocation and irrigation withdrawals have separate paths. [Nutrient export](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_nutrient.f90#L35-L137)

**Unit:** kg.

Monthly and yearly records sum completed months, and average annual divides yearly sums by `time%yrs_prt`. [Individual periods](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_output.f90#L30-L85), [Basin aggregation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_reservoir_output.f90#L25-L98)

[Back to the output table](README.md).
