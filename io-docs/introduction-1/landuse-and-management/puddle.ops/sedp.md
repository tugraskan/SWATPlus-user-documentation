---
description: "Organic phosphorus concentration (read but not used in dev 5d5a7a53)"
---

# sedp

**Code reference:** `pudl_db(ic)%sedp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_operations_module.f90#L22), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_read_puddle.f90#L42)).

Organic (sediment-bound) phosphorus concentration (`ppm`, struct default `0.0`) intended for standing paddy water after puddling. Keep the column in each row so subsequent fields remain aligned.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
