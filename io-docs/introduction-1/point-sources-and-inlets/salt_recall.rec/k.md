---
description: "Record number"
---

# k

**Code reference:** `k` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read_salt.f90#L25), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read_salt.f90#L106-L109)).

Leading integer identifier on each row of `salt_recall.rec`. During parsing, [`recall_read_salt.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read_salt.f90#L106-L109) reads this integer into `i` to select `rec_salt(i)`, then backspaces and re-reads it into local variable `k`. Note that `recall_read_salt` is not called in SWAT+ dev (`5d5a7a53`).
