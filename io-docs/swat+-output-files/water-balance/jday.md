---
description: "Day of year"
---

# jday

**Code reference:** `time%day` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L18)).

Julian day of the year (`1–365`, or `1–366` in leap years) on which the row is written: the daily date for `_day`, the month-end day for `_mon`, `time%day_end_yr` for `_yr`, and the final simulation day for `_aa`. [HRU write](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L61), [Basin write](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_output.f90#L72).

**Unit:** n/a (dimensionless calendar index; blank in the units row).

[Back to the output table](README.md).
