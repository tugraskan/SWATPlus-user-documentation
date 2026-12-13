---
description: Julian day (or subdaily step index) in an organic/mineral recall file
---

# jday

**Code reference:** `jday` and `jday1` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read.f90#L22), [`jday1`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read.f90#L39), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read.f90#L164)).

Integer Julian day of the year (`1`–`366`). For daily records (`type = 1` in [`recall.rec`](../recall.rec/README.md)), `jday1` indexes the day-of-year slot in `recall(i)%hd(jday1, iyrs)` ([`recall_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read.f90#L136), [`recall_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read.f90#L164)).
