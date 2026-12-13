---
description: Fraction of HRU that drains into wetland (read but not used by SWAT+ dev (9ad57fee))
---

# hru\_frac

**Code reference:** `wet_hyddb(ires)%frac` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_data_module.f90#L93)).

SWAT+ dev (9ad57fee) reads and stores hru_frac but does not use it in a calculation. Changing this value does not affect model results in this version.
