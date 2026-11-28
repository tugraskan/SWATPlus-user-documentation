---
description: Overland flow Manning's n minimum (read but not used in main 6f515368 and dev aa4179fe)
---

# ovn\_min

**Code reference:** `overland_n(il)%ovn_min` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/landuse_data_module.f90#L60), [read](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/overland_n_read.f90#L44)).

Suggested minimum overland Manning's n value (default `0.5`) included as reference guidance for calibration.

*(Note: In SWAT+ main (6f515368) and dev (aa4179fe), this column is parsed into memory but is not used in simulation calculations).*
