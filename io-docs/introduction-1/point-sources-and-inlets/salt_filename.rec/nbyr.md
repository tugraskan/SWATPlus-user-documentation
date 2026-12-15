---
description: Number of years header value in a salt-ion recall file
---

# nbyr

**Code reference:** `nbyr` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read_salt.f90#L24), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read_salt.f90#L117)).

Integer number of years read from line 2 of `'salt_filename'.rec`. Used to allocate the second dimension of `rec_salt(i)%hd_salt` (`366 x nbyr` for daily, `12 x nbyr` for monthly, or `1 x nbyr` for yearly) in [`recall_read_salt.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read_salt.f90#L131-L147). Note that `recall_read_salt` is not called in SWAT+ dev (`5d5a7a53`).
