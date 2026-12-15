---
description: "Number of regions"
---

# mreg

**Code reference:** `mreg` -> `db_mx%res_out` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_read_elements.f90#L19), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_read_elements.f90#L38), [stored](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_read_elements.f90#L74)).

Total number of reservoir cataloging units defined in [`res_catunit.def`](README.md) (`integer`, dimensionless, default `0`), stored in `db_mx%res_out`.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
