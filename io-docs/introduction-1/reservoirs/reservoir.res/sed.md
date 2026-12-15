---
description: Pointer to the reservoir and wetland sediment file
---

# sed

**Code reference:** `res_dat_c(ires)%sed` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_data_module.f90#L10)).

The pointer to the reservoir and wetland sediment file is a foreign key referencing [name](../sediment.res/name.md) in [**sediment.res**](../sediment.res/), matched in [`res_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_read.f90#L140-L144).
