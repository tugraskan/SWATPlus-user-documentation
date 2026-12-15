---
description: Latitude of the object
---

# lat

**Code reference:** `ob(i)%lat` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L340)).

Latitude of the object in decimal degrees, positive north of the equator (range -90 to 90).

SWAT+ main (6f515368) and dev (5d5a7a53) use this connect-file value only for HRUs, and only its sign. It sets when the base-zero heat units and the management-schedule skip flag are reset (on dev the yearly irrigation total used by decision tables is reset at the same points; before dev commit 7ddecce (including `aa4179fe`), the southern-hemisphere reset cleared the total of the HRU left in a counter from an earlier loop instead of the HRU being reset): on [day 181 if the latitude is below 0](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/time_control.f90#L253-L269), otherwise [at the end of the year](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/time_control.f90#L356-L366).
