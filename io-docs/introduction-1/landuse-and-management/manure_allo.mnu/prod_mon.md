---
description: "Average monthly manure production at the source object"
---

# prod\_mon

**Code reference:** `mallo(imro)%src(i)%prod_mon` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/manure_allocation_module.f90#L33), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/manure_allocation_read.f90#L69)).

Array of 12 monthly manure production values (`tons/month`, default `0.0`) at the source object. On the first day of each month (`time%day_mo == 1`), [`mallo_control.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mallo_control.f90#L32-L36) adds `prod_mon(time%day_mo)` to `bal_d%stor` and `bal_d%prod` (note that in `9ad57fee`, lines `25` and `33–35` run with `isrc = 0` outside a source loop).
