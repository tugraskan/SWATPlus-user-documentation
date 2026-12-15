---
description: Maximum execution count in scen_dtl.upd.
---

# max\_hits

**Code reference:** `upd_cond(i)%max_hits` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calibration_data_module.f90#L46), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cal_cond_read.f90#L56)).

Intended maximum number of times the referenced update table may execute during the simulation (integer, struct default `0`).

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
