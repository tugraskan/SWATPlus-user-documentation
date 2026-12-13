---
description: Pointer to the heavy metal initialization file (read but not used in dev 9ad57fee)
---

# hmet

**Code reference:** `aqu_init_dat_c(iaqu)%hmet` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aquifer_module.f90#L80)).

Intended pointer to a heavy metal initialization record. [`aqu_read_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_read_init.f90#L53) reads it, but SWAT+ does not simulate heavy metals in aquifers.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
