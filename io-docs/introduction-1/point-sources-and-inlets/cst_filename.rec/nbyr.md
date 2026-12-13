---
description: Number of years header value in a general-constituent recall file
---

# nbyr

**Code reference:** `nbyr` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_cs.f90#L25), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_cs.f90#L116)).

Integer number of years read from line 2 of `'cst_filename'.rec`. Used to allocate the second dimension of `rec_cs(i)%hd_cs` (`366 x nbyr` for daily, `12 x nbyr` for monthly, or `1 x nbyr` for yearly) in [`recall_read_cs.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read_cs.f90#L130-L146). Note that `recall_read_cs` is not called in SWAT+ dev (`9ad57fee`).
