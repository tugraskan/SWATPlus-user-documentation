---
description: Four-digit calendar year printed in SWAT+ landscape losses output files.
---

# yr

**Code reference:** [`time_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/time_module.f90#L21), [`hru_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_output.f90#L81)

Four-digit calendar year (`time%yrc`) on which the record is written. For monthly, yearly, and average-annual outputs, this column records the calendar year at write time (`time%end_mo == 1`, `time%end_yr == 1`, or `time%end_sim == 1`).
