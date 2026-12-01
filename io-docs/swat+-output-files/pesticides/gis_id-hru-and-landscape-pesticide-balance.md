---
description: "HRU GIS identifier or basin placeholder in HRU and landscape pesticide files."
---

# gis_id

**Code reference:** `ob(iob)%gis_id` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L355); [HRU writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_pesticide_output.f90#L25-L39)).

GIS identifier assigned to the HRU object in `hru_pest_*` (`iob = sp_ob1%hru + j - 1`), or the hardcoded placeholder `1` (`"       1"`) in `basin_ls_pest_*` ([basin writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_ls_pest_output.f90#L41-L45)).

**Unit:** none (identifier).

The same identifier convention applies across daily, monthly, yearly, and average-annual TXT and CSV files.

[Back to schema](hru-landscape-pesticide-balance.md).
