---
description: Calendar month in a salt-ion recall file
---

# mo

**Code reference:** `mo` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_salt.f90#L20), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_salt.f90#L200)).

Integer calendar month (`1`–`12`). For monthly records (`typ = 2` in [`salt_recall.rec`](../salt_recall.rec/README.md)), `mo` indexes the monthly slot in `rec_salt(i)%hd_salt(istep, iyrs)`. Note that `recall_read_salt` is not called in SWAT+ dev (`9ad57fee`).
