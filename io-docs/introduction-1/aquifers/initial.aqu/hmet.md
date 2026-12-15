---
description: Pointer to the heavy metal initialization file (read but not used in dev 5d5a7a53)
---

# hmet

**Code reference:** `aqu_init_dat_c(iaqu)%hmet` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aquifer_module.f90#L80)).

Intended pointer to a heavy metal initialization record. [`aqu_read_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aqu_read_init.f90#L53) reads it, but SWAT+ does not simulate heavy metals in aquifers.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
