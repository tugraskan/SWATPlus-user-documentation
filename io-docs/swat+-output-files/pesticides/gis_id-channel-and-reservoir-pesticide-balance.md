---
description: "Channel or reservoir GIS identifier (or basin placeholder 1) in pesticide output."
---

# gis_id

**Code reference:** `ob(iob)%gis_id` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L355); [channel writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cha_pesticide_output.f90#L26-L40); [reservoir writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pesticide_output.f90#L23-L37)).

GIS identifier assigned to the SD channel (`iob = sp_ob1%chandeg + j - 1`) or reservoir (`iob = sp_ob1%res + j - 1`), or the hardcoded placeholder `1` (`"       1"`) in `basin_ch_pest_*` and `basin_res_pest_*` ([basin channel writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_ch_pest_output.f90#L38-L42); [basin reservoir writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_res_pest_output.f90#L38-L42)).

**Unit:** none (identifier).

Consistent across daily, monthly, yearly, and average-annual TXT and CSV outputs.

[Back to schema](channel-reservoir-pesticide-balance.md).
