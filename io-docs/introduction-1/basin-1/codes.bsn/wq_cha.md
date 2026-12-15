---
description: Legacy channel water quality code (read but not used in dev 5d5a7a53)
---

# wq\_cha

**Code reference:** `bsn_cc%wq` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_module.f90#L37), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_read_cc.f90#L24)).

Legacy integer control code for channel water quality (struct default `0`). Instream nutrient routing is instead controlled by [qual2e](qual2e.md).

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
