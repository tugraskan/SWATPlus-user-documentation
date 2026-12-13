---
description: "Day of year"
---

# jday

**Code reference:** `time%day` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_module.f90#L18)).

Day of year (`time%day`). In `hru_salt_day`, this is the current simulation day; in `hru_salt_mon`, `hru_salt_yr`, and `hru_salt_aa`, it is the day of year at the end of the month, year, or simulation ([daily writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_salt_output.f90#L48); [average-annual writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_salt_output.f90#L310)).

This field has no physical unit in the output table.

[Back to the output table](README.md).
