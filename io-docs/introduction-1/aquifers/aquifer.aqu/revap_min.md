---
description: Threshold depth from surface to water table for revap to occur
---

# revap\_min

**Code reference:** `aqudb(i)%revap_min` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aquifer_module.f90#L22)).

Water moves from the aquifer to the unsaturated zone only when the depth from the surface to the water table is strictly less than _revap\_min_ (m). Otherwise, [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aqu_1d_control.f90#L130-L135) sets revap to 0. See [revap](revap.md) for the revap equation.
