---
description: Perennial leaf turnover rate with maximum stress
---

# leaf\_tov\_max

**Code reference:** `pldb(ic)%leaf_tov_max` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_data_module.f90#L81)).

Turnover applies to perennials with the `moisture_gro` trigger ([`pl_leaf_senes.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_leaf_senes.f90#L87-L104)).

Maximum-stress perennial leaf-turnover time, in months. SWAT+ combines it with leaf_tov_min and converts the result to a daily turnover fraction as 1 / (30 × leaf_tov_mon).
