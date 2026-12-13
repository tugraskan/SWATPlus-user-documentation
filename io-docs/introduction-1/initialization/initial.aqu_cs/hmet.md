---
description: "Name of the referenced heavy-metal initialization record (read but not used in dev 9ad57fee)"
---

# hmet

**Code reference:** `aqu_init_dat_c_cs(iaqu)%hmet` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aquifer_module.f90#L90)).

Intended pointer to a heavy-metal initialization record, read in [`aqu_read_init_cs.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_read_init_cs.f90#L63) and never subsequently read.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
