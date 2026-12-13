---
description: Intended initial shallow-aquifer storage (calibration handling and output only)
---

# aqu\_init

**Code reference:** `hlt_db(i)%gw` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_module.f90#L26)).

Intended initial shallow aquifer storage in mm. SWAT+ dev (9ad57fee) reads it, but uses it only in calibration parameter handling and calibration output; it does not initialize the simulated HRU-lte shallow aquifer storage.
