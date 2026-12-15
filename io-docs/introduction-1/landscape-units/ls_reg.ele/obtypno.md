---
description: "Object identifier"
---

# obtypno

**Code reference:** `reg_elem(i)%obtypno` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calibration_data_module.f90#L215), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reg_read_elements.f90#L157)).

Sequential integer identifier of the model object specified by [`obtyp`](obtyp.md) (`integer`, dimensionless, default `0`), resolved as an HRU or LSU number in [`reg_read_elements.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reg_read_elements.f90#L172-L192).

Note that [`reg_read_elements.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reg_read_elements.f90#L1-L205) is never called in SWAT+ dev (`5d5a7a53`).
