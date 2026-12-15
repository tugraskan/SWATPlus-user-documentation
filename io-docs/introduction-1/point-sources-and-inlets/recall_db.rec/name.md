---
description: Name of the recall database record
---

# name

**Code reference:** `recall_db(i)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_module.f90#L6), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recalldb_read.f90#L49)).

Name (`character(len=13)`) of the recall database record. A reservoir decision-table action can reference this value through its `file_pointer` field ([`dtbl_res_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/dtbl_res_read.f90#L92)).
