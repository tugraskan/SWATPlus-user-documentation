---
description: "Export-coefficient set name in exco.exc"
---

# name

**Code reference:** `exco_db(ii)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/exco_module.f90#L17), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/exco_db_read.f90#L47)).

Record name (`character(len=16)`) identifying this export-coefficient database set. Standalone `exco` objects reference rows in `exco.exc` by row index (`ob(iob)%props` from `exco.con`), while [`recall.rec`](../recall.rec/README.md) entries with `type = 4` match `fname` against `exco_db(iexco_om)%name` in [`recall_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read.f90#L187).
