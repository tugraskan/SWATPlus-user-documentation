---
description: Pointer to the reservoir hydrology file
---

# hyd

**Code reference:** `res_dat_c(ires)%hyd` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_data_module.f90#L8)).

The pointer to the reservoir hydrology file is a foreign key referencing [name](../hydrology.res/name.md) in [**hydrology.res**](../hydrology.res/), matched in [`res_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_read.f90#L114-L116).
