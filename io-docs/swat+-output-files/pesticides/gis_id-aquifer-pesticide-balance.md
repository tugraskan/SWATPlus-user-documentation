---
description: "Aquifer GIS identifier or basin placeholder 1 in aquifer pesticide files."
---

# gis_id

**Code reference:** `ob(iob)%gis_id` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L357); [aquifer writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_pesticide_output.f90#L24-L38)).

GIS identifier assigned to the aquifer object (`iob = sp_ob1%aqu + j - 1`) in `aquifer_pest_*`, or the hardcoded placeholder `1` (`"       1"`) in `basin_aqu_pest_*` ([basin writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_aqu_pest_output.f90#L41-L45)).

**Unit:** none (identifier).

Consistent across daily, monthly, yearly, and average-annual TXT and CSV outputs.

[Back to schema](aquifer-pesticide-balance.md).
