---
description: "Reservoir stage; not used"
---

# res_stage

**Code reference:** `res_stage` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L112), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1132)).

Reservoir stage for the connection, in m. SWAT+ reads it but does not store or use it; the reservoir head is the ground elevation of `res_cell` ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1132-L1139)). *(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).* This is listed in `MODEL_ISSUES.md`.
