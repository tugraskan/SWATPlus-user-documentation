---
description: "Calendar month (time%mo)"
---

# mon

**Code reference:** `time%mo` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/time_module.f90#L19); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ru_output.f90#L23-L61)).

`mon` reports the calendar month (`1`–`12`) at the time the record is written.

- In `ru_day` and `ru_mon`, it identifies the simulated day or completed month (`time%end_mo == 1`).
- In `ru_yr` and `ru_aa`, it prints `time%mo` on the trigger day (`12` at year-end, or the final simulation month when a run ends mid-year).

This identifier column has no physical unit (blank in `.csv` units headers; collapsed out of `.txt` units headers).

[Back to the output table](README.md).
