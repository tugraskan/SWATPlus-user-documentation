---
description: Number of years header value in a salt-ion recall file
---

# nbyr

**Code reference:** `nbyr` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_salt.f90#L24), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_salt.f90#L117)).

Integer number of years read from line 2 of `'salt_filename'.rec`. Used to allocate the second dimension of `rec_salt(i)%hd_salt` (`366 x nbyr` for daily, `12 x nbyr` for monthly, or `1 x nbyr` for yearly) in [`recall_read_salt.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_salt.f90#L131-L147). Note that `recall_read_salt` is not called in SWAT+ dev (`9ad57fee`).
