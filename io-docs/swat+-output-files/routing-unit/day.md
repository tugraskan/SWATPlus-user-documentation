---
description: "Day of month (time%day_mo)"
---

# day

**Code reference:** `time%day_mo` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L25); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ru_output.f90#L23-L61)).

`day` reports the calendar day of the month (`1`–`31`) at the time the record is written.

- In `ru_day`, it is the current day of the month.
- In `ru_mon`, it is the last day of the completed month (`time%end_mo == 1`).
- In `ru_yr` and `ru_aa`, it prints `time%day_mo` on the trigger day (`31` at full year-end, or the final day of simulation when a run ends mid-year).

This identifier column has no physical unit (blank in `.csv` units headers; collapsed out of `.txt` units headers).

[Back to the output table](README.md).
