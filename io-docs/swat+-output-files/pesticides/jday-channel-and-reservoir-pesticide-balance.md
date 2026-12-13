---
description: "Julian day of year on the reporting date in channel and reservoir pesticide files."
---

# jday

**Code reference:** `time%day` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_module.f90#L18); [channel writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cha_pesticide_output.f90#L36-L40)).

Julian day of the simulation year (`1–366`) on the reporting date (`i6` in TXT, unpadded integer in CSV).

**Unit:** none (day of year).

Daily rows print on active `day_print` steps (`pco%int_day_cur == pco%int_day`), monthly rows at calendar month end (`time%end_mo == 1`), yearly rows at year end (`time%end_yr == 1`), and average-annual rows on the final simulation day (`time%end_sim == 1`) across `channel_pest_*`, `reservoir_pest_*`, `basin_ch_pest_*`, and `basin_res_pest_*` ([reservoir periods](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_pesticide_output.f90#L45-L94)).

[Back to schema](channel-reservoir-pesticide-balance.md).
