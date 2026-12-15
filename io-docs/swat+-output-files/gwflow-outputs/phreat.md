---
description: "Phreatophyte water uptake"
---

# phreat

**Code reference:** `gw_hyd_ss(i)%phyt` for daily cell output ([daily writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1191-L1216)).

Groundwater removed by phreatophyte transpiration in the cell, from [phreato.gw](../../introduction-1/gwflow/phreato.gw/README.md) and [phreato_cell.gw](../../introduction-1/gwflow/phreato_cell.gw/README.md). Removal is negative. Before dev commit 14bb35b (including `aa4179fe`), this column was headed `phytorem`.

**Unit:** m3/day.

**Period treatment:** daily rows print the daily cell value. Monthly rows divide the separate `gw_hyd_ss_mo` array by `time%day_mo`; yearly rows divide `gw_hyd_ss_yr` by `time%day_end_yr`. Average-annual rows sum the yearly daily means and divide by `real(time%nbyr)`. See [monthly](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1347), [yearly](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1787), and [average annual](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2335).

[Back to the cell water-balance schema](cell-water-balance.md).
