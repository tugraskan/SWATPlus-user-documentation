---
description: "Nitrogen transferred from the aquifer to the soil by the GWFlow module"
---

# gwsoiln

**Code reference:** `bnb_d%gwsoiln` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_landscape_module.f90#L101)), `hnb_d(j)%gwsoiln` ([HRU assignment](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_control.f90#L784)).

Nitrate nitrogen intended to represent groundwater-to-soil solute transfer when `gw_soil_flag == 1` and `gw_solute_flag == 1`. In `nut_nlch`, SWAT+ adds `hru_soil(j, jj, 1)` to each layer's nitrate pool and sums it into `gwsoiln(j)` before `hru_control` copies it to `hnb_d(j)%gwsoiln`. However, at `5d5a7a53`, [`gwflow_soil.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_soil.f90#L24) initializes `solmass(100) = 0.` and never assigns solute masses before calculating `layer_transfer` into `hru_soil` (`#L110-L115`), so `gwsoiln` is always `0.000` in HRU, LSU, and basin outputs. [Daily reset](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sim_initday.f90#L107), [GWFlow transfer loop](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_soil.f90#L111-L116), [Nitrate pool and diagnostic](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/nut_nlch.f90#L60-L66).

**Unit:** kg N/ha for daily, monthly, and yearly rows; kg N/ha/year for average-annual rows (units line prints `kgha`).

See [spatial and time aggregation](README.md#spatial-and-time-aggregation) for how daily values are combined.

[Back to the output table](README.md).
