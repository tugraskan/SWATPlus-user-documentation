---
description: "Object identifier"
---

# obtypno

**Code reference:** `rcu_elem(i)%obtypno` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calibration_data_module.f90#L223), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_read_elements.f90#L165)).

Sequential object identifier (`integer`, dimensionless, default `0`). In [`res_read_elements.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_read_elements.f90#L178), it is copied into `rcu_cal(ireg)%num(ires)`, which is never read afterward.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
