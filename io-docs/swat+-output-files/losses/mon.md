---
description: Calendar month printed in SWAT+ landscape losses output files.
---

# mon

**Code reference:** [`time_module.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_module.f90#L19), [`hru_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_output.f90#L81)

Calendar month (`time%mo`, 1–12) on which the record is written. For monthly (`time%end_mo == 1`), yearly (`time%end_yr == 1`), and average-annual (`time%end_sim == 1`) outputs, this column records the month at write time (always `12` for full-year yearly output, or the ending calendar month for `_aa`).
