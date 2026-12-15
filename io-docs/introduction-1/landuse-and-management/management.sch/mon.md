---
description: Month operation is scheduled for
---

# mon

**Code reference:** `sched(isched)%mgt_ops(iop)%mon` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_operations_module.f90#L160), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/read_mgtops.f90#L28)).

Integer calendar month (`1–12`, default `0`; enter `0` for heat-unit-scheduled operations or `skip`). Together with [day](day.md), SWAT+ converts it to a Julian day `jday` in [`read_mgtops.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/read_mgtops.f90#L35-L37) and triggers date-scheduled operations when `mgt%mon == time%mo` and `mgt%day == time%day_mo` in [`mgt_operatn.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_operatn.f90#L49-L62).
