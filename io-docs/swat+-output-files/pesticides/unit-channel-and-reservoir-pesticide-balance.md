---
description: "Sequential channel or reservoir index (or basin placeholder 1) in pesticide output."
---

# unit

**Code reference:** `j` ([channel writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cha_pesticide_output.f90#L17-L40); [reservoir writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_pesticide_output.f90#L16-L37)); `"       1"` ([basin channel writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_ch_pest_output.f90#L38-L42); [basin reservoir writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_res_pest_output.f90#L38-L42)).

Sequential channel (`1..sp_ob%chandeg`) or reservoir (`1..sp_ob%res`) index in `channel_pest_*` and `reservoir_pest_*`, or the hardcoded placeholder `1` (`"       1"`) in `basin_ch_pest_*` and `basin_res_pest_*`.

**Unit:** none (object index).

Written identically across daily, monthly, yearly, and average-annual TXT and CSV files.

[Back to schema](channel-reservoir-pesticide-balance.md).
