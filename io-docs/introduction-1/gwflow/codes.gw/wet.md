---
description: "Wetland exchange (1 = on)"
---

# wet

**Code reference:** `gw_wet_flag` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L296), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L247)).

1 turns the process on; 0 (or a missing setting) leaves it off. When on, groundwater flows into wetlands whose stage is below the water table, and wetland water seeps to the aquifer otherwise ([`gwflow_wetland.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_wetland.f90#L68-L72)). Every wetland starts with a bed thickness of 0.25 m; [gwflow.wetland](../gwflow.wetland/README.md) can replace it ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1151-L1157)).

SWAT+ sets it to 0 when LSU links are used ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L342), [`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L354)).
