---
description: "Groundwater uptake by phreatophytes"
---

# phreat

**Code reference:** `phyt_grid` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L548)); `gw_hyd_grid_mo%phyt` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L142)).

Groundwater taken up by phreatophytes. Negative values are groundwater removed by transpiration. Before dev commit 14bb35b (including `aa4179fe`), this column was headed `phytorem`.

**Unit:** mm.

The daily value is summed over active cells, divided by the full basin area, and converted from m3 to mm. Monthly and yearly basin values sum these daily values; average annual divides the simulation total by `real(time%nbyr)`. The phreatophyte loop does not check `gw_state(cell_id)%stat == 1`, so a listed non-interior cell is still drawn down, but only interior cells are summed here ([producer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_phreatophyte.f90#L25-L51); [normalization](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L837); [average-annual divisor](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2286)).

[Back to the daily schema](daily-basin-water-balance.md) · [Back to the longer-period schema](longer-period-basin-water-balance.md).
