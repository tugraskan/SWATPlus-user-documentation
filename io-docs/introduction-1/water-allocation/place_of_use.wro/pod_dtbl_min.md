---
description: "Decision table name for minimum POD level"
---

# dtbl_min (POD)

**Code reference:** `pou(ipou)%pod(ipod)%dtbl_min` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_module.f90#L21), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L97)).

25-character name of a decision table intended to set the minimum level of the POD for withdrawal (default: `""`). Neither crosswalked nor evaluated.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
