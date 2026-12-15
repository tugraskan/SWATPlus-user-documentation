---
description: Julian day in a salt-ion recall file
---

# jday

**Code reference:** `jday` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read_salt.f90#L19), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read_salt.f90#L200)).

Integer Julian day (`1`–`366`). For daily records (`typ = 1` in [`salt_recall.rec`](../salt_recall.rec/README.md)), `jday` indexes the daily slot in `rec_salt(i)%hd_salt(istep, iyrs)`. Note that `recall_read_salt` is not called in SWAT+ dev (`5d5a7a53`).
