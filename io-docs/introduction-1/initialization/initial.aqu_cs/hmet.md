---
description: "Name of the referenced heavy-metal initialization record (read but not used in main 6f515368 and dev aa4179fe)"
---

# hmet

**Code reference:** `aqu_init_dat_c_cs(iaqu)%hmet` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L90)).

Intended pointer to a heavy-metal initialization record, read in [`aqu_read_init_cs.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_read_init_cs.f90#L63) and never subsequently read.

*(Note: In SWAT+ main (6f515368) and dev (aa4179fe), this column is parsed into memory but is not used in simulation calculations).*
