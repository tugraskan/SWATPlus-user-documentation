---
description: "Calendar year"
---

# yr

**Code reference:** `time%yrc` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/time_module.f90#L21)).

Calendar year (`time%yrc`). In `hru_salt_day`, `hru_salt_mon`, and `hru_salt_yr`, this is the current calendar year; in `hru_salt_aa`, it is the calendar year of the final simulation day ([daily writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_salt_output.f90#L48); [average-annual writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_salt_output.f90#L310)).

This field has no physical unit in the output table.

[Back to the output table](README.md).
