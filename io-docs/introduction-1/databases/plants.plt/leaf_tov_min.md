---
description: Perennial leaf turnover rate with minimum stress
---

# leaf\_tov\_min

**Code reference:** `pldb(ic)%leaf_tov_min` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/plant_data_module.f90#L80)).

File heading: `leaf_tov_mn` (SWAT+ dev example files and the reference database; SWAT+ reads the column by position).

Turnover applies to perennials with the `moisture_gro` trigger ([`pl_leaf_senes.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_leaf_senes.f90#L87-L104)).

Minimum-stress perennial leaf-turnover time, in months. SWAT+ converts the stress-adjusted monthly turnover time to a daily turnover fraction as 1 / (30 × leaf_tov_mon). That fraction of leaf mass and leaf carbon drops to surface residue every growing day ([`pl_leaf_senes.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_leaf_senes.f90#L110-L140)). On SWAT+ dev the routine also moves 60% of the leaf's N and P to the stem on every such day, leaving 40% in the leaf, and the dropped leaf carries the remaining N and P in proportion to the dropped mass. SWAT+ main gave the dropped leaf 0.68 × its mass × the plant N (P) fraction.
