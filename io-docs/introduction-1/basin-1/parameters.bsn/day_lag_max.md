---
description: Maximum days to lag hydrographs (overwritten with 2 in dev 5d5a7a53)
---

# day\_lag\_max

**Code reference:** `bsn_prm%day_lag_mx` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_module.f90#L132), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_read_prm.f90#L24)).

Maximum number of days (`days`, integer, struct default `0`) used to dimension lagged hydrograph storage arrays for HRUs, routing units, and channels in [`hyd_connect.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hyd_connect.f90#L340-L341) and [`flow_hyd_ru_hru.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/flow_hyd_ru_hru.f90#L29-L53).

In SWAT+ dev (`5d5a7a53`), [`basin_prm_default.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_prm_default.f90#L60) unconditionally sets `bsn_prm%day_lag_mx = 2` after reading **parameters.bsn**, so any value entered in the file is ignored.
