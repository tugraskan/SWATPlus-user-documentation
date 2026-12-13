---
description: "Initial concentration-set name"
---

# init

**Code reference:** `canal(ic)%init` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_module.f90#L194), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_canal_read.f90#L44,L53)).

25-character name of the initial concentration set in the canal (default: `""`). The initial-concentration crosswalk in [`water_canal_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_canal_read.f90#L63) is an empty comment.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
