---
description: Julian day of simulation year printed in SWAT+ landscape losses output files.
---

# jday

**Code reference:** [`time_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L18), [`hru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L81)

Day of the year (`time%day`, 1–365 or 1–366 in leap years) on which the record is written. For monthly (`time%end_mo == 1`), yearly (`time%end_yr == 1`), and average-annual (`time%end_sim == 1`) outputs, this column records the Julian day of the final day of the printed month, year, or simulation (`time%day` at write time).
