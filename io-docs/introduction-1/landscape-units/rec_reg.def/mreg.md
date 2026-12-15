---
description: "Number of regions"
---

# mreg

**Code reference:** `mreg` -> `db_mx%rec_reg` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/rec_read_elements.f90#L18), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/rec_read_elements.f90#L86), [stored](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/rec_read_elements.f90#L119)).

Total number of point-source regions defined in [`rec_reg.def`](README.md) (`integer`, dimensionless, default `0`), stored in `db_mx%rec_reg`.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
