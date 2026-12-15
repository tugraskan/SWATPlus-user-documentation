---
description: Net primary productivity target in plant_gro.sft.
---

# npp

**Code reference:** `plcal(i)%lum(ilum)%meas%npp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calibration_data_module.f90#L245), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_read_regions_cal.f90#L86)).

Average annual net primary productivity (dry-weight biomass) target (`t/ha`, struct default `0.`).

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
