---
description: Weather station name
---

# wst

**Code reference:** `ob(i)%wst_c` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L349)).

The wst value is a foreign key matching the name field in weather-sta.cli. SWAT+ uses that name to resolve the weather-station record for the object.

A name that matches no station, including `null`, [leaves the object on the first station](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L350) in weather-sta.cli with no warning.

{% hint style="warning" %}
SWAT+ looks the name up with a [binary search](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/search.f90#L18-L44) and [does not sort the station names](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cli_staread.f90#L64-L70). Keep weather-sta.cli sorted by name; otherwise a valid name can be missed.
{% endhint %}
