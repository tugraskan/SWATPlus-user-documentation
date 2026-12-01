---
description: "Julian day of year on the reporting date in HRU and landscape pesticide files."
---

# jday

**Code reference:** `time%day` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L18); [HRU writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_pesticide_output.f90#L35-L39)).

Julian day of the simulation year (`1–366`) on the date the row is written (`i6` in TXT, unpadded integer in CSV).

**Unit:** none (day of year).

On daily rows, `jday` is the printed simulation day (`pco%day_print == "y"` and `pco%int_day_cur == pco%int_day`). Monthly, yearly, and average-annual rows record the date on which the summary fires: calendar month end (`time%end_mo == 1`), calendar year end (`time%end_yr == 1`), and final simulation day (`time%end_sim == 1`), respectively, in both `hru_pest_*` and `basin_ls_pest_*` ([period writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_pesticide_output.f90#L47-L92)).

[Back to schema](hru-landscape-pesticide-balance.md).
