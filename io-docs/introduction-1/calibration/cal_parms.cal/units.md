---
description: Units label for a calibration parameter in cal_parms.cal.
---

# units

**Code reference:** `cal_parms(i)%units` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calibration_data_module.f90#L1-L12), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cal_parm_read.f90#L42)).

Human-readable unit string (struct default `"null"`) describing the units of the corresponding parameter.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
