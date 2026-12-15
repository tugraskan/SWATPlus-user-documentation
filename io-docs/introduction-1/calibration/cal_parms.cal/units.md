---
description: Units label for a calibration parameter in cal_parms.cal.
---

# units

**Code reference:** `cal_parms(i)%units` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calibration_data_module.f90#L1-L12), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cal_parm_read.f90#L42)).

Human-readable unit string (struct default `"null"`) describing the units of the corresponding parameter.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
