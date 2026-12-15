---
description: Pointer to the reservoir hydrology file
---

# hyd

**Code reference:** `res_dat_c(ires)%hyd` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_data_module.f90#L8)).

The pointer to the reservoir hydrology file is a foreign key referencing [name](../hydrology.res/name.md) in [**hydrology.res**](../hydrology.res/), matched in [`res_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_read.f90#L114-L116).
