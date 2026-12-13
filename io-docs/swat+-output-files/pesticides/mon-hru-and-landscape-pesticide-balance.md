---
description: "Calendar month on the reporting date in HRU and landscape pesticide files."
---

# mon

**Code reference:** `time%mo` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_module.f90#L19); [HRU writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pesticide_output.f90#L35-L39)).

Calendar month (`1–12`) on the reporting date (`i6` in TXT, unpadded integer in CSV).

**Unit:** none (calendar month).

In `hru_pest_*` and `basin_ls_pest_*`, monthly rows are emitted only when `time%end_mo == 1`, yearly rows when `time%end_yr == 1`, and average-annual rows on the final simulation day `time%end_sim == 1` ([HRU periods](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pesticide_output.f90#L47-L92); [basin periods](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_ls_pest_output.f90#L53-L100)).

[Back to schema](hru-landscape-pesticide-balance.md).
