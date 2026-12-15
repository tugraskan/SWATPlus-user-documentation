---
description: Initial snow water equivalent
---

# snow\_h2o

**Code reference:** `hlt_db(i)%snow` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_module.f90#L29)).

This value is entered in mm. SWAT+ dev (5d5a7a53) reads it, but uses it only in calibration parameter handling and calibration output; it does not initialize the simulated HRU-lte snow water equivalent.
