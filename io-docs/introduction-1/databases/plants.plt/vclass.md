---
description: Vegetation class of the plant, also used as the plant class in calibration conditions
---

# vclass

**Code reference:** `pldb(ic)%vclass` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_data_module.f90#L98)); plant class `pl_class(ic)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_data_module.f90#L6)).

Column 57. Vegetation class, up to 18 characters, such as `row_crop`, `close_grown`, `grassland`, `forest` or `orchard`; quote it if it contains spaces. SWAT+ dev copies it into the plant class `pl_class` ([`plant_parm_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_parm_read.f90#L105-L107)). A `pl_class` condition in [calibration.cal](../../calibration/calibration.cal/conds.md) compares its target text with that class ([`cal_conditions.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cal_conditions.f90#L89-L92)). No other routine reads the column.

{% hint style="warning" %}
The condition looks up the class with the number of the object being calibrated (for example the HRU number), not with the number of the plant growing there ([`cal_conditions.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cal_conditions.f90#L50-L51)). It therefore compares against the class of whichever plants.plt record has that number. This comes from source reading.
{% endhint %}

In a 55-column NAM line (accepted only when [event](../../basin-1/codes.bsn/event.md) in codes.bsn is not 0), the class is column 54.
