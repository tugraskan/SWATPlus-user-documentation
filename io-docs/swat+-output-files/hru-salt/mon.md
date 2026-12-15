---
description: "Month"
---

# mon

**Code reference:** `time%mo` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/time_module.f90#L19)).

Calendar month (`time%mo`, 1–12). In `hru_salt_day`, this is the current month; in `hru_salt_mon`, `hru_salt_yr`, and `hru_salt_aa`, it is the month at the end of the month, year, or simulation ([daily writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_salt_output.f90#L48); [average-annual writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_salt_output.f90#L310)).

This field has no physical unit in the output table.

[Back to the output table](README.md).
