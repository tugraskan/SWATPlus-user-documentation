---
description: Intended initial shallow-aquifer flow (calibration handling and output only)
---

# aqu\_sh\_flo

**Code reference:** `hlt_db(i)%gwflow` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_module.f90#L27)).

Intended initial shallow aquifer flow in mm. SWAT+ dev (5d5a7a53) reads it, but uses it only in calibration parameter handling and calibration output; it does not initialize the simulated HRU-lte shallow aquifer flow.
