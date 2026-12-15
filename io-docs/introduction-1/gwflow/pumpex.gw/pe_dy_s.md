---
description: "First day of year of the pumping period"
---

# pe_dy_s

**Code reference:** `pe_dy_s` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L139), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L970)).

Day of year (1–365) on which the period starts; that day is included ([`gwflow_pump_ext.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_pump_ext.f90#L39-L41)). It is ignored when [pe_yr_s](pe_yr_s.md) is before the first simulation year.
