---
description: "Name of the referenced heavy-metal initialization record (read but not used in dev 9ad57fee)"
---

# hmet

**Code reference:** `ch_init_cs(ich)%hmet` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/channel_data_module.f90#L54)).

Intended pointer to a heavy-metal initialization record, read in [`ch_read_init_cs.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_read_init_cs.f90#L48) and never subsequently read.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
