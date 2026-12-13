---
description: Initial Leaf Area Index
---

# lai\_init

**Code reference:** `pcomdb(icom)%pl(iplt)%lai` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/plant_data_module.f90#L129), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/readpcom.f90#L69)).

Initial Leaf Area Index (`m^2/m^2`, default `0.0`, range `0.0–8.0`) at the start of the simulation. In [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/plant_init.f90#L308-L312), SWAT+ dev assigns `pcom(j)%plg(ipl)%lai` to `lai_init`, capped at the plant's maximum LAI ([lai\_pot](../../databases/plants.plt/untitled-15.md)), when [lc\_status](lc_status.md) is `"y"`, and overrides it to `0.0` when `lc_status` is `"n"`.
