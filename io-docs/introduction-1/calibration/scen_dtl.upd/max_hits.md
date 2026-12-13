---
description: Maximum execution count in scen_dtl.upd.
---

# max\_hits

**Code reference:** `upd_cond(i)%max_hits` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calibration_data_module.f90#L46), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cal_cond_read.f90#L56)).

Intended maximum number of times the referenced update table may execute during the simulation (integer, struct default `0`).

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
