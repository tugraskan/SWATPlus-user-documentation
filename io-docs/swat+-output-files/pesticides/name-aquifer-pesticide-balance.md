---
description: "Aquifer name (or first aquifer name in basin files) in aquifer pesticide output."
---

# name

**Code reference:** `ob(iob)%name` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L337); [aquifer writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_pesticide_output.f90#L24-L38)).

Object name (up to 16 characters) of the aquifer (`iob = sp_ob1%aqu + j - 1`) in `aquifer_pest_*`. In `basin_aqu_pest_*`, the writer sets `iob = sp_ob1%aqu` ([basin writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_aqu_pest_output.f90#L24-L45)), so every basin row prints the first aquifer's name rather than a basin label.

**Unit:** none (object name).

Written in both TXT and CSV outputs across all four reporting periods.

[Back to schema](aquifer-pesticide-balance.md).
