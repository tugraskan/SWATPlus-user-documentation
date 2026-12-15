---
description: "Groundwater exchange with floodplains"
---

# floodplain

**Code reference:** `fpln_grid` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L546)); `gw_hyd_grid_mo%fpln` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L139)).

Signed groundwater exchange with floodplain areas.

**Unit:** mm.

The daily diagnostic is summed over active cells and divided by the full basin area, then converted from m3 to mm. Monthly and yearly basin values sum these normalized daily diagnostics. Average-annual output divides the simulation accumulator by `real(time%nbyr)`, the configured simulation-year count, rather than `time%yrs_prt` or a separately counted set of reporting years.

Positive values indicate floodplain/channel water entering groundwater; negative values indicate groundwater discharge to that surface-water system ([producer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_floodplain.f90#L100)).

On SWAT+ `dev`, the channel sediment routine calls this exchange when more than 5% of the flow goes overbank. The exchange routine uses cell elevation plus the configured channel depth as the stage. For a cell shared with the main channel, it subtracts the main-channel exchange area from the floodplain area (note that the initialization loop compares converted `gw_fp_cellid` against unconverted `gw_chan_id`). It uses a unit hydraulic gradient and limits each exchange to available cell or channel storage. The matching surface-water change goes to channel storage ([overbank call](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_sediment3.f90#L132-L168); [cell overlap matching](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1207); [stage and overlap](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_floodplain.f90#L55-L83); [storage cap and transfer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_floodplain.f90#L84-L102)).

The basin accumulators are updated independently of whether daily output is enabled and ignore `nyskip` warm-up gating ([normalization and accumulation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L835); [average-annual divisor](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2286)).

[Back to the daily schema](daily-basin-water-balance.md) · [Back to the longer-period schema](longer-period-basin-water-balance.md).
