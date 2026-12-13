---
description: "Day of month on the reporting date in HRU and landscape pesticide files."
---

# day

**Code reference:** `time%day_mo` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_module.f90#L25); [HRU writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pesticide_output.f90#L35-L39)).

Day of the calendar month (`1–31`) on the reporting date (`i6` in TXT, unpadded integer in CSV).

**Unit:** none (day of month).

Both `hru_pest_*` and `basin_ls_pest_*` print the simulation date at output time: the daily print step for `_day`, the last day of each calendar month for `_mon`, the last day of each simulation year for `_yr`, and the final simulation day for `_aa` ([HRU writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pesticide_output.f90#L47-L92)).

[Back to schema](hru-landscape-pesticide-balance.md).
