---
description: "Number of days to draw down storage to zero"
---

# ddown_days

**Code reference:** `wtow(iwtow)%ddown_days` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_module.f90#L182), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_tower_read.f90#L43)).

Number of days to draw down water-tower storage to zero (`days`; uninitialized in the derived-type definition).

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
