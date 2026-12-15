---
description: Water temperature in an organic/mineral recall file
---

# temp

**Code reference:** `recall(i)%hd%temp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L51), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read.f90#L158-L171)).

Water temperature (`deg C`; Fortran default: `0.`). Read into `recall(i)%hd` and copied to `ob(icmd)%hd(1)` during simulation in [`command.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L327-L346).
