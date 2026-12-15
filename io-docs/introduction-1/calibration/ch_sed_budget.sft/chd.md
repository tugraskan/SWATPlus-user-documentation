---
description: Target channel downcutting or accretion rate in ch_sed_budget.sft.
---

# chd

**Code reference:** `chcal(i)%ord(iord)%meas%chd` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calibration_data_module.f90#L292), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_orders_cal.f90#L122)).

Target annual channel bed downcutting or accretion rate (`mm/yr`, struct default `0.`).

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
