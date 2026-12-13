---
description: "Decision table name for maximum POR level"
---

# dtbl_max (POR)

**Code reference:** `pou(ipou)%por(ipor)%dtbl_max` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_module.f90#L42), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L106)).

25-character decision table name intended to cap return flows at the POR (default: `""`).

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
