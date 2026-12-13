---
description: "Record number"
---

# k

**Code reference:** `k` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_cs.f90#L26), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_cs.f90#L105-L108)).

Leading integer identifier on each row of `cs_recall.rec`. During parsing, [`recall_read_cs.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_cs.f90#L105-L108) reads this integer into `i` to select `rec_cs(i)`, then backspaces and re-reads it into local variable `k`. Note that `recall_read_cs` is not called in SWAT+ dev (`9ad57fee`).
