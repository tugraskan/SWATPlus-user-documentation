---
description: Specific yield of the shallow aquifer
---

# aqu\_sp\_yld

**Code reference:** `hlt_db(i)%sy` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_module.f90#L21)).

Specific yield is the drainable-water volume divided by the total soil or rock volume, so it is dimensionless. SWAT+ dev (9ad57fee) reads this value, but uses it only in calibration parameter handling and calibration output; it does not affect HRU-lte simulation calculations.
