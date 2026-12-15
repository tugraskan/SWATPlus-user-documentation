---
description: "Fractions by row and column"
---

# grid_val(i,j)

**Code reference:** `grid_val(i,j)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L46), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1733)).

For a structured grid with `read_type` = `array`, `n_rows` lines of `n_cols` fractions. The array they are read into is never allocated, and the values are not copied to the cells ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1731-L1734)). *(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).* The mineral reaction routine is empty in this source.
