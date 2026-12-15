---
description: First simulation year for climate adjustments or third rdt action index in calibration.cal.
---

# year1

**Code reference:** `cal_upd(i)%year1` ([read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cal_parmchg_read.f90#L68), [use](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cal_conditions.f90#L239-L251)).

Starting simulation year index (integer, struct default `0`) for `precip` and `temp` climate adjustments in [`cal_conditions.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cal_conditions.f90#L239-L251). For `obj_typ = "rdt"`, a non-zero value selects a third action row index at [`cal_conditions.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cal_conditions.f90#L148-L150).
