---
description: "Channel whose floodplain covers the cell"
---

# gw_fp_chanid

**Code reference:** `gw_fp_chanid(i)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L304), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1178)).

Number of the SWAT+ channel whose floodplain covers the cell. The exchange runs when that channel floods and uses its depth `chd` for the stage ([`gwflow_floodplain.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_floodplain.f90#L55-L64)). The number is not checked against the number of channels.
