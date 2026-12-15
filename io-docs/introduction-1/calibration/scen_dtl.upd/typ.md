---
description: Update table type in scen_dtl.upd.
---

# typ

**Code reference:** `upd_cond(i)%typ` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calibration_data_module.f90#L48), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cal_cond_read.f90#L56)).

Intended update table category (up to 25 characters, struct default `""`; source comments list `"lu_change"` and `"hru_fr_change"`).

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
