---
description: Calendar month printed in SWAT+ landscape losses output files.
---

# mon

**Code reference:** [`time_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/time_module.f90#L19), [`hru_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_output.f90#L81)

Calendar month (`time%mo`, 1–12) on which the record is written. For monthly (`time%end_mo == 1`), yearly (`time%end_yr == 1`), and average-annual (`time%end_sim == 1`) outputs, this column records the month at write time (always `12` for full-year yearly output, or the ending calendar month for `_aa`).
