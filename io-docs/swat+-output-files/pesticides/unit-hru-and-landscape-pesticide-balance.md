---
description: "Sequential HRU index or basin placeholder in HRU and landscape pesticide files."
---

# unit

**Code reference:** `j` ([HRU writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pesticide_output.f90#L16-L39)); `"       1"` ([basin writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_ls_pest_output.f90#L41-L45)).

Sequential HRU index (`1..sp_ob%hru`) in `hru_pest_*`, or the hardcoded placeholder `1` (`"       1"`) in `basin_ls_pest_*`.

**Unit:** none (object index).

Written with `i8` in individual HRU TXT files (or `a` for `"       1"` in basin TXT files) and comma-separated in CSV variants across daily, monthly, yearly, and average-annual outputs.

[Back to schema](hru-landscape-pesticide-balance.md).
