---
description: Specific yield of the shallow aquifer
---

# aqu\_sp\_yld

**Code reference:** `hlt_db(i)%sy` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_module.f90#L21)).

Specific yield is the drainable-water volume divided by the total soil or rock volume, so it is dimensionless. SWAT+ dev (5d5a7a53) reads this value, but uses it only in calibration parameter handling and calibration output; it does not affect HRU-lte simulation calculations.
