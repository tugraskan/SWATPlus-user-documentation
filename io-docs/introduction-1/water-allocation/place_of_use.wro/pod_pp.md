---
description: "POD record tag"
---

# pp (POD)

**Code reference:** `pp` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L17), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L95)).

5-character record tag (for example `pod`) read into local variable `pp` at the start of each POD row ([`water_allocation_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L95)). Its value is not checked or stored.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
