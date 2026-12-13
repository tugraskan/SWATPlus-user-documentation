---
description: Overland flow Manning's n minimum (read but not used in dev 9ad57fee)
---

# ovn\_min

**Code reference:** `overland_n(il)%ovn_min` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/landuse_data_module.f90#L60), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/overland_n_read.f90#L44)).

Suggested minimum overland Manning's n value (default `0.5`) included as reference guidance for calibration.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
