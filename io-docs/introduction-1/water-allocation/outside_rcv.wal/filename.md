---
description: "Filename associated with the outside-basin receiving object"
---

# filename

**Code reference:** `orcv(ircv)%filename` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_allocation_module.f90#L172), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_orcv_read.f90#L45)).

25-character filename string for the outside-basin receiving object (default: `""`). Note that [`water_orcv_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_orcv_read.f90#L1-L54) is not called in SWAT+ dev (`5d5a7a53`).

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
