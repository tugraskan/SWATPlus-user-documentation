---
description: "Comparison token for each alternative"
---

# alt(ic,ial)

**Code reference:** `dtbl_flo(i)%alt(ic,ial)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/conditional_module.f90#L34)).

Comparison token for condition row `ic` in alternative `ial`; enter one per alternative. Numeric conditions use `<`, `>`, `<=`, `>=`, `=`, or `'/='`, and a hyphen skips them. Category conditions behave differently; see [lum.dtl alt](../lum.dtl/alt.md). [`cond_real.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cond_real.f90#L19-L52)
