---
description: "Groundwater storage at the before-solution checkpoint"
---

# vbef

**Code reference:** `vbef_grid` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L159)).

Groundwater storage at the simulator's before-solution checkpoint, summed over active cells (`gw_state%stat == 1`) and converted to an equivalent depth over the full basin area `bsn%area_tot_ha * 10000` ([normalization](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L818)).

The simulator computes cell `vbef` from current head, bottom elevation, area, and specific yield at the start of its lateral-solution section ([checkpoint](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_simulate.f90#L295-L300)). In SWAT+ dev (`5d5a7a53`), channel exchange is applied through the cell source/sink total in the same solution, so `vbef` no longer includes that day's `gw_sw` and `sw_gw` ([solver source/sink sum](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_simulate.f90#L201-L210)). Before dev commit 14bb35b (including `aa4179fe`), `gwflow_channel_exch` changed cell `head` directly before this checkpoint.

**Unit:** mm.

This field appears in the daily file only; it is not a column in the monthly, yearly, or average-annual basin water-balance files.

[Back to the daily basin water-balance schema](daily-basin-water-balance.md).
