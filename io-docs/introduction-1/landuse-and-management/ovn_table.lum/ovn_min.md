---
description: Overland flow Manning's n minimum (read but not used in dev 5d5a7a53)
---

# ovn\_min

**Code reference:** `overland_n(il)%ovn_min` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/landuse_data_module.f90#L60), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/overland_n_read.f90#L44)).

Suggested minimum overland Manning's n value (default `0.5`) included as reference guidance for calibration.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
