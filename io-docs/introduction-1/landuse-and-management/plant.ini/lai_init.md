---
description: Initial Leaf Area Index
---

# lai\_init

**Code reference:** `pcomdb(icom)%pl(iplt)%lai` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_data_module.f90#L130), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/readpcom.f90#L69)).

Initial Leaf Area Index (`m^2/m^2`, default `0.0`, range `0.0–8.0`) at the start of the simulation. In [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_init.f90#L308-L312), SWAT+ dev assigns `pcom(j)%plg(ipl)%lai` to `lai_init`, capped at the plant's maximum LAI ([lai\_pot](../../databases/plants.plt/untitled-15.md)), when [lc\_status](lc_status.md) is `"y"`, and overrides it to `0.0` when `lc_status` is `"n"`.
