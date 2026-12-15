---
description: Pointer to the wetland file
---

# surf\_stor

**Code reference:** `hru_db(i)%dbsc%surf_stor` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_module.f90#L165)).

The pointer to the wetland file is a foreign key referencing [name](../../wetlands/wetland.wet/name.md) in [**wetland.wet**](../../wetlands/wetland.wet/) ([`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wet_initial.f90#L41-L45)).

Use `null` for an HRU without a wetland. A name that matches no record also leaves the HRU without a wetland, and SWAT+ writes a "not found" warning ([`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wet_initial.f90#L127-L128)).
