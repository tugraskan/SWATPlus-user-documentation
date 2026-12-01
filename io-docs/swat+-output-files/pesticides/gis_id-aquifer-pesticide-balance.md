---
description: "Aquifer GIS identifier or basin placeholder 1 in aquifer pesticide files."
---

# gis_id

**Code reference:** `ob(iob)%gis_id` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L355); [aquifer writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_output.f90#L24-L38)).

GIS identifier assigned to the aquifer object (`iob = sp_ob1%aqu + j - 1`) in `aquifer_pest_*`, or the hardcoded placeholder `1` (`"       1"`) in `basin_aqu_pest_*` ([basin writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aqu_pest_output.f90#L41-L45)).

**Unit:** none (identifier).

Consistent across daily, monthly, yearly, and average-annual TXT and CSV outputs.

[Back to schema](aquifer-pesticide-balance.md).
