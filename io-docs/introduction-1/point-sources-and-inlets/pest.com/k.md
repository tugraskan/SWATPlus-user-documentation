---
description: "Record number in pest.com"
---

# k

**Code reference:** `k` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read.f90#L28), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read.f90#L229-L232)).

Leading integer identifier on each recall row in `pest.com`. [`recall_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read.f90#L229-L232) reads this integer into `i` to select `rec_pest(i)`, then backspaces and re-reads it into local variable `k`.
