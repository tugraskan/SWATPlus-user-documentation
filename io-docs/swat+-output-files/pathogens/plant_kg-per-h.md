---
description: "Plant diagnostic initialized from input; not refreshed from foliage"
---

# plant_kg/h

**Code reference:** `hpath_bal(ihru)%path(ipath)%plant = path_soil_ini(ipath_db)%plt(ipath)` ([`pathogen_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pathogen_init.f90#L83)).

This balance component receives the plant entry from the selected initialization record. The initializer puts that entry only in the output diagnostic and starts the live `cs_pl%pl_on%path` array at zero. Wash-off and net die-off or regrowth later change the live state, so do not interpret this diagnostic as current foliage pathogen storage ([`pathogen_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pathogen_init.f90#L71-L84); [`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_process.f90#L37-L56)).

**Unit:** unresolved. The printed heading says `kg/h`, the balance declaration says `kg/ha`, and the underlying constituent state is annotated `cfu`. The inspected code does not establish a consistent conversion between these bases; do not read the printed suffix as a verified per-hour rate.

Monthly output averages this diagnostic over calendar-month days (`ndays(time%mo + 1) - ndays(time%mo)`). The yearly writer divides the sum of the monthly means by `12.` and then resets the yearly record; average-annual output divides the sum of the yearly values by `time%yrs_prt` ([`hru_pathogen_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pathogen_output.f90#L43-L96)). See the [family table](README.md) for layout and `hru_path_aa.csv` format limitations.

[Back to the output table](README.md).
