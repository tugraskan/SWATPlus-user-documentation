---
description: "Filename associated with the outside-basin receiving object"
---

# filename

**Code reference:** `orcv(ircv)%filename` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_module.f90#L172), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_orcv_read.f90#L45)).

25-character filename string for the outside-basin receiving object (default: `""`). Note that [`water_orcv_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_orcv_read.f90#L1-L54) is not called in SWAT+ dev (`9ad57fee`).

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
