---
description: Calendar month printed in SWAT+ landscape losses output files.
---

# mon

**Code reference:** [`time_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L19), [`hru_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L81)

Calendar month (`time%mo`, 1–12) on which the record is written. For monthly (`time%end_mo == 1`), yearly (`time%end_yr == 1`), and average-annual (`time%end_sim == 1`) outputs, this column records the month at write time (always `12` for full-year yearly output, or the ending calendar month for `_aa`).
