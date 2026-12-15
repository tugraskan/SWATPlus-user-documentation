---
description: "Average soil water"
---

# sw_ave

**Code reference:** `bwb_d%sw` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_landscape_module.f90#L21)).

Average soil water content in the profile. On printed daily rows for full HRUs, landscape units, and the basin, the writers overwrite `sw` with `(sw_init + sw_final) / 2` (where `sw_init` advances only on printed daily rows, and in `lsu_output`/`basin_output` only when daily water balance is enabled). However, `_mon` accumulates daily end-of-day `soil(j)%sw` before that midpoint calculation, and `_mon`, `_yr`, and `_aa` divide the accumulated daily sum (`//`) by calendar month length, `time%day_end_yr`, and `time%days_prt`, respectively. HRU-LTE supplies current `hlt(isd)%sw` directly without a daily midpoint step. [HRU assignment](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_control.f90#L756), [HRU writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_output.f90#L40-L71), [LSU writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/lsu_output.f90#L85-L102), [Basin writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_output.f90#L62-L78), [HRU-LTE assignment](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_control.f90#L382), [Period averaging](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_landscape_module.f90#L1156).

**Unit:** mm.

[Back to the output table](README.md).
