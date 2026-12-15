---
description: Soil water used for the plant uptake concentration
---

# resistance\_n

**Code reference:** `pestdb(ip)%resistance_n` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pesticide_data_module.f90#L22)).

The blended value is used in the uptake equation under [pl\_uptake](pl_uptake.md) ([`pest_pl_up.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pest_pl_up.f90#L71-L73)).

Sets which soil water content is used to compute the pesticide concentration for plant uptake:

* 0: use the actual soil water content
* 1 (default): use the field-capacity water content
* between 0 and 1: a linear blend, soil water = actual + resistance\_n × max(0, field capacity − actual)
