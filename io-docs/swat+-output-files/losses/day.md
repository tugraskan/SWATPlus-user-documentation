---
description: Day of month printed in SWAT+ landscape losses output files.
---

# day

**Code reference:** [`time_module.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_module.f90#L25), [`hru_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_output.f90#L81)

Day of the calendar month (`time%day_mo`, 1–31) on which the record is written. For monthly (`time%end_mo == 1`), yearly (`time%end_yr == 1`), and average-annual (`time%end_sim == 1`) outputs, this column records the calendar day at write time (for example, the last day of the month or simulation).
