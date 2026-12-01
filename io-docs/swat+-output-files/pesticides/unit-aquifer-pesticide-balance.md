---
description: "Sequential aquifer index or basin placeholder 1 in aquifer pesticide files."
---

# unit

**Code reference:** `j` ([aquifer writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_output.f90#L16-L38)); `"       1"` ([basin writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aqu_pest_output.f90#L41-L45)).

Sequential aquifer index (`1..sp_ob%aqu`) in `aquifer_pest_*`, or the hardcoded placeholder `1` (`"       1"`) in `basin_aqu_pest_*`.

**Unit:** none (object index).

Written with `i8` in individual TXT files (or `a` for `"       1"` in basin TXT files) and comma-separated in CSV variants across all four reporting periods.

[Back to schema](aquifer-pesticide-balance.md).
