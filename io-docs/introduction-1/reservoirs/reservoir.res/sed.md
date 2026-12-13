---
description: Pointer to the reservoir and wetland sediment file
---

# sed

**Code reference:** `res_dat_c(ires)%sed` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_data_module.f90#L10)).

The pointer to the reservoir and wetland sediment file is a foreign key referencing [name](../sediment.res/name.md) in [**sediment.res**](../sediment.res/), matched in [`res_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_read.f90#L140-L144).
