---
description: "Julian day of year on the reporting date in aquifer pesticide files."
---

# jday

**Code reference:** `time%day` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L18); [aquifer writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_output.f90#L34-L38)).

Julian day of the simulation year (`1–366`) on the reporting date (`i6` in TXT, unpadded integer in CSV).

**Unit:** none (day of year).

Daily rows print on active `day_print` steps (`pco%int_day_cur == pco%int_day`), monthly rows at calendar month end (`time%end_mo == 1`), yearly rows at year end (`time%end_yr == 1`), and average-annual rows on the final simulation day (`time%end_sim == 1`) in `aquifer_pest_*` and `basin_aqu_pest_*` ([aquifer periods](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_output.f90#L44-L99)).

[Back to schema](aquifer-pesticide-balance.md).
