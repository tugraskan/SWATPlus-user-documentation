---
description: "Numeric action applied when this module condition entry is satisfied"
---

# action

**Code reference:** `ctbl(ictbl)%mods(imod)%con(ii)%action` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_conditions_module.f90#L19)).

Daily reservoir outflow volume ($\text{m}^3$/day) assigned directly to `ht2%flo` in [`res_rel_conds.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_rel_conds.f90#L68) when the module condition entry is satisfied. If no entry in the module is satisfied, outflow is set to `0.`.
