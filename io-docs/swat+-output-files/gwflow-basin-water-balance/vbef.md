---
description: "Groundwater storage at the before-solution checkpoint"
---

# vbef

**Code reference:** `vbef_grid` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_module.f90#L154)).

Groundwater storage at the simulator's before-solution checkpoint, summed over active cells (`gw_state%stat == 1`) and converted to an equivalent depth over the full basin area `bsn%area_tot_ha * 10000` ([normalization](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L870)).

The simulator computes cell `vbef` from current head, bottom elevation, area, and specific yield at the start of its lateral-solution section ([checkpoint](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_simulate.f90#L308-L313)). Because `gwflow_channel_exch` runs earlier in the daily command loop and modifies cell `head` directly ([channel head update](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_channel_exch.f90#L102-L105)), `vbef` already reflects daily `gw_sw` and `sw_gw` head changes and is not an untouched start-of-day storage.

**Unit:** mm.

This field appears in the daily file only; it is not a column in the monthly, yearly, or average-annual basin water-balance files.

[Back to the daily basin water-balance schema](daily-basin-water-balance.md).
