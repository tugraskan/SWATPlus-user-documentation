---
description: Calendar month in a salt-ion recall file
---

# mo

**Code reference:** `mo` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read_salt.f90#L20), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read_salt.f90#L200)).

Integer calendar month (`1`–`12`). For monthly records (`typ = 2` in [`salt_recall.rec`](../salt_recall.rec/README.md)), `mo` indexes the monthly slot in `rec_salt(i)%hd_salt(istep, iyrs)`. Note that `recall_read_salt` is not called in SWAT+ dev (`5d5a7a53`).
