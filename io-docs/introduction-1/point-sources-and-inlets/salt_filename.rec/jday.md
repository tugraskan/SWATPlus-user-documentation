---
description: Julian day in a salt-ion recall file
---

# jday

**Code reference:** `jday` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_salt.f90#L19), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_salt.f90#L200)).

Integer Julian day (`1`–`366`). For daily records (`typ = 1` in [`salt_recall.rec`](../salt_recall.rec/README.md)), `jday` indexes the daily slot in `rec_salt(i)%hd_salt(istep, iyrs)`. Note that `recall_read_salt` is not called in SWAT+ dev (`9ad57fee`).
