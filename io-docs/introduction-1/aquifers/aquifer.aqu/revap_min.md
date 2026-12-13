---
description: Threshold depth from surface to water table for revap to occur
---

# revap\_min

**Code reference:** `aqudb(i)%revap_min` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aquifer_module.f90#L22)).

Water moves from the aquifer to the unsaturated zone only when the depth from the surface to the water table is strictly less than _revap\_min_ (m). Otherwise, [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_1d_control.f90#L130-L135) sets revap to 0. See [revap](revap.md) for the revap equation.
