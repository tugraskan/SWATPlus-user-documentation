---
description: "Value compared against the source variable"
---

# val

**Code reference:** `ctbl(ictbl)%conds(ii)%scon(icc)%val` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_conditions_module.f90#L14)).

Threshold value compared against [var](var.md) in [`res_rel_conds.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_rel_conds.f90#L28-L34). Units match the selected source variable ($\text{m}^3$ for `stor` and `inflo`; Julian day integer via `int(val)` when `var` is `day`).
