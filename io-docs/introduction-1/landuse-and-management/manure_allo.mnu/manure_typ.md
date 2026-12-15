---
description: "Manure type name referencing an entry in fertilizer.frt"
---

# manure\_typ

**Code reference:** `mallo(imro)%src(i)%manure_typ` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_allocation_module.f90#L28), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_allocation_read.f90#L67)).

Character string (`len=25`, default `""`) acting as a foreign key referencing [name](../../databases/fertilizer.frt/name_fertdb.md) in [**fertilizer.frt**](../../databases/fertilizer.frt/README.md). Matched against `fertdb%fertnm` in [`manure_allocation_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/manure_allocation_read.f90#L72-L77) to set `src(i)%fertdb`, which selects the nutrient composition applied via `pl_fert` in [`mallo_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mallo_control.f90#L55-L59).
