---
description: Intended initial shallow-aquifer storage (calibration handling and output only)
---

# aqu\_init

**Code reference:** `hlt_db(i)%gw` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_module.f90#L26)).

Intended initial shallow aquifer storage in mm. SWAT+ dev (5d5a7a53) reads it, but uses it only in calibration parameter handling and calibration output; it does not initialize the simulated HRU-lte shallow aquifer storage.
