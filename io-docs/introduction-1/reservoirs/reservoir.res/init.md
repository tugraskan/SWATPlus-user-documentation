---
description: Pointer to the reservoir and wetland initialization file
---

# init

**Code reference:** `res_dat_c(ires)%init` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_data_module.f90#L7)).

The pointer to the reservoir and wetland initialization file is a foreign key referencing [name](../initial.res/name.md) in [**initial.res**](../initial.res/), matched in [`res_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_read.f90#L81-L82).
