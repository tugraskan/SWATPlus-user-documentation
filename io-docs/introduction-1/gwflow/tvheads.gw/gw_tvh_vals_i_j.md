---
description: "Head for each simulation year, m"
---

# gw_tvh_vals(i,j)

**Code reference:** `gw_tvh_vals(i,j)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L430), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1465)).

Head for each simulation year, in m, one value per year ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1465)). *(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).* Boundary cells use their `init` head from [cells.gw](../cells.gw/init.md) instead.
