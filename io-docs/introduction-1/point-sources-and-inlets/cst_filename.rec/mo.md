---
description: Calendar month in a general-constituent recall file
---

# mo

**Code reference:** `mo` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_cs.f90#L21), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_cs.f90#L199)).

Integer calendar month (`1`–`12`). For monthly records (`typ = 2` in [`cs_recall.rec`](../cs_recall.rec/README.md)), `mo` indexes the monthly slot in `rec_cs(i)%hd_cs(istep, iyrs)`. Note that `recall_read_cs` is not called in SWAT+ dev (`9ad57fee`).
