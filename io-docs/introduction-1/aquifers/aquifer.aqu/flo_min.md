---
description: Threshold depth from surface to water table for groundwater flow to occur
---

# flo\_min

**Code reference:** `aqudb(i)%flo_min` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aquifer_module.f90#L21)).

Groundwater flow occurs only when the depth from the surface to the water table is less than or equal to _flo\_min_ (m). Otherwise, [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aqu_1d_control.f90#L110-L116) sets the day's groundwater flow to 0. When flow occurs, it follows the recession equation described in [alpha\_bf](alpha_bf.md).
