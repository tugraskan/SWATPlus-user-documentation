---
description: "Puddling operation name"
---

# name

**Code reference:** `pudl_db(ic)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_operations_module.f90#L18), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_read_puddle.f90#L42)).

Character string (`len=40`, default `""`) identifying the puddling parameter set. Referenced by [op\_data2](../management.sch/op_data2.md) on `pudl` operations in `management.sch` ([`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_sched.f90#L591-L595)) and by the `option` column on `puddle` decision-table actions in `lum.dtl` ([`dtbl_lum_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/dtbl_lum_read.f90#L266-L267), [`actions.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/actions.f90#L965-L969)).
