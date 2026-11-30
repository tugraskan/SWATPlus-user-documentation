---
description: "Julian day of the simulation year (time%day)"
---

# jday

**Code reference:** `time%day` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L18); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L23-L61)).

`jday` reports the Julian day of the current calendar year (`1`–`365`, or `1`–`366` in leap years) at the time the record is written.

- In `ru_day`, it is the current simulated day.
- In `ru_mon`, `ru_yr`, and `ru_aa`, the same `time%day` field is printed when the period summary triggers (`time%end_mo == 1`, `time%end_yr == 1`, or `time%end_sim == 1`).

This identifier column has no physical unit (blank in `.csv` units headers; collapsed out of `.txt` units headers).

[Back to the output table](README.md).
