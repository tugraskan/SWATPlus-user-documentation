---
description: Fraction of HRU that drains into wetland (read but not used by SWAT+ dev (5d5a7a53))
---

# hru\_frac

**Code reference:** `wet_hyddb(ires)%frac` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_data_module.f90#L93)).

SWAT+ dev (5d5a7a53) reads and stores hru_frac but does not use it in a calculation. Changing this value does not affect model results in this version.
