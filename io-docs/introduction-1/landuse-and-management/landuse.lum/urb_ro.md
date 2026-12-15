---
description: Pointer to the urban database
---

# urban

**Code reference:** `lum(ilu)%urb_lu` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/landuse_data_module.f90#L12), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/landuse_read.f90#L56)).

Character string (`len=40`, default `""`) acting as a foreign key referencing [name](../../databases/urban.urb/name_urbdb.md) in [**urban.urb**](../../databases/urban.urb/README.md), or `"null"` for non-urban land uses. SWAT+ matches `lum(ilu)%urb_lu` against `urbdb%urbnm` during plant/land-use initialization in [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_init.f90#L383-L388) to set `hru(iihru)%luse%urb_lu`.
