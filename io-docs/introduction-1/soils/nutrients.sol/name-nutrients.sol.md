---
description: Name of the soil nutrient record
---

# name (nutrients.sol)

**Code reference:** `solt_db(isolt)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soil_data_module.f90#L14)).

The name of the soil nutrient record (Fortran struct default: `"default"`) is a primary key referenced by [nutrients](../../initialization/soil_plant.ini/nutrients.md) in [**soil\_plant.ini**](../../initialization/soil_plant.ini/) and matched during HRU initialization in [`hru_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_read.f90#L88).
