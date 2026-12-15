---
description: Pointer to the overland Manning's n database
---

# ov\_mann

**Code reference:** `lum(ilu)%ovn` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/landuse_data_module.f90#L16), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/landuse_read.f90#L56)).

Character string (`len=40`, default `""`) acting as a foreign key referencing [name](../ovn_table.lum/name_ovn.md) in [**ovn\_table.lum**](../ovn_table.lum/README.md). SWAT+ matches `lum(ilu)%ovn` against `overland_n%name` during initialization in [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_init.f90#L391-L396) to set `hru(iihru)%luse%ovn`.
