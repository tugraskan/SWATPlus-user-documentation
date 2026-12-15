---
description: "One fraction for all cells"
---

# single_value

**Code reference:** `single_value` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L178), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1729)).

For a structured grid with `read_type` = `single`, one fraction for the whole grid. It is assigned only to a row-by-column array that is never allocated or copied to the cells ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1728-L1730)). *(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).* The mineral reaction routine is empty in this source.
