---
description: Name of the management schedule
---

# name (management.sch)

**Code reference:** `sched(isched)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_operations_module.f90#L177), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_read_mgtops.f90#L61)).

Character string (`len=40`, default `""`) naming the management schedule. This primary key is referenced by [mgt](../landuse.lum/mgt.md) in [**landuse.lum**](../landuse.lum/README.md) ([`landuse_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/landuse_read.f90#L72)). All names in `management.sch` must be unique.
