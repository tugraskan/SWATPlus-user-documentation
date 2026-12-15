---
description: "Pesticide input name linked to this reservoir (not used)"
---

# pst

**Code reference:** `res_dat_c_cs(ires)%pst` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_data_module.f90#L18)).

Character name parsed into `res_dat_c_cs(ires)%pst` by [`res_read_salt_cs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_read_salt_cs.f90#L43). `res_dat%pst` is never assigned or read during simulation.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
