---
description: "Ammonia nitrogen storage in the reservoir"
---

# nh3_stor

**Code reference:** `res(j)%nh3` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L41)).

Ammonia nitrogen remaining in the reservoir on the reporting date. Incoming hydrographs, initialization, allocation transfers, irrigation withdrawals, soluble N settling (`nsolr`, `soln_stl_fr`), release export, and low-volume resets (`wbody%flo < 1.e-6`) all change this mass. [Nutrient settling and export](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_nutrient.f90#L35-L145)

**Unit:** kg.

The writer reports the current end-of-period storage snapshot in all four periods (`res(j)%nh3` or basin sum `bres%nh3`). [Individual period writes](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_output.f90#L20-L85), [Basin aggregation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_reservoir_output.f90#L22-L97)

[Back to the output table](README.md).
