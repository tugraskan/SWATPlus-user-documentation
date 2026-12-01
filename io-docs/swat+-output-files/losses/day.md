---
description: Day of month printed in SWAT+ landscape losses output files.
---

# day

**Code reference:** [`time_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L25), [`hru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L81)

Day of the calendar month (`time%day_mo`, 1–31) on which the record is written. For monthly (`time%end_mo == 1`), yearly (`time%end_yr == 1`), and average-annual (`time%end_sim == 1`) outputs, this column records the calendar day at write time (for example, the last day of the month or simulation).
