---
description: Pointer to the reservoir and wetland initialization file
---

# init

**Code reference:** `res_dat_c(ires)%init` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_data_module.f90#L7)).

The pointer to the reservoir and wetland initialization file is a foreign key referencing [name](../initial.res/name.md) in [**initial.res**](../initial.res/), matched in [`res_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_read.f90#L81-L82).
