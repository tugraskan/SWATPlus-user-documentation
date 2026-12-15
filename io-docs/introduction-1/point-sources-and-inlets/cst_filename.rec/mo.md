---
description: Calendar month in a general-constituent recall file
---

# mo

**Code reference:** `mo` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read_cs.f90#L21), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_read_cs.f90#L199)).

Integer calendar month (`1`–`12`). For monthly records (`typ = 2` in [`cs_recall.rec`](../cs_recall.rec/README.md)), `mo` indexes the monthly slot in `rec_cs(i)%hd_cs(istep, iyrs)`. Note that `recall_read_cs` is not called in SWAT+ dev (`5d5a7a53`).
