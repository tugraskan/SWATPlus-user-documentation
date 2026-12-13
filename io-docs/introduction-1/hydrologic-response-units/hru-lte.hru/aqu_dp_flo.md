---
description: Intended initial deep-aquifer storage (calibration handling and output only)
---

# aqu\_dp\_flo

**Code reference:** `hlt_db(i)%gwdeep` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_module.f90#L28)).

Intended initial deep-aquifer storage (mm), retained under the Editor field name `aqu_dp_flo`. SWAT+ dev (9ad57fee) reads this value into `hlt_db%gwdeep` and handles and prints it during calibration, but does not copy it into the simulated deep-aquifer storage.

**Current use:** [storage declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_module.f90#L28); [calibration output](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calsoft_control.f90#L86).
