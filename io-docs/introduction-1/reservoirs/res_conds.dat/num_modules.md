---
description: "Number of release modules associated with this table"
---

# num\_modules

**Code reference:** `ctbl(ictbl)%num_modules` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_conditions_module.f90#L32)).

Number of release modules associated with this condition table. SWAT+ allocates `ctbl(ictbl)%mods(num_modules)` in [`res_read_conds.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_read_conds.f90#L32-L34) and reads each module block in sequence.
