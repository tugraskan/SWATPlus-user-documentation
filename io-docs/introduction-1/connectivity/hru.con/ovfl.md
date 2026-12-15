---
description: Intended overbank-flooding pointer (printed in connectivity output)
---

# ovfl

**Code reference:** `ob(i)%props2` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L352)).

Intended overbank-flooding pointer. This HRU connectivity value does not control HRU flooding calculations in SWAT+ dev (`5d5a7a53`), but it is printed as `props2` in connectivity output when `hydcon` is enabled. For chandeg.con, the value is [copied to a variable](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L378) that no calculation reads.

**Current use:** [connectivity output](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hyd_connect_out.f90#L19).
