---
description: "Name of the referenced heavy-metal initialization record (read but not used in dev 5d5a7a53)"
---

# hmet

**Code reference:** `ch_init_cs(ich)%hmet` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L54)).

Intended pointer to a heavy-metal initialization record, read in [`ch_read_init_cs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_init_cs.f90#L48) and never subsequently read.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
