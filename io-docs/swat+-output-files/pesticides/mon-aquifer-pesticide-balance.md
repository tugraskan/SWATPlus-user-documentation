---
description: "Calendar month on the reporting date in aquifer pesticide files."
---

# mon

**Code reference:** `time%mo` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L19); [aquifer writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_output.f90#L34-L38)).

Calendar month (`1–12`) on the reporting date (`i6` in TXT, unpadded integer in CSV).

**Unit:** none (calendar month).

In `aquifer_pest_*` and `basin_aqu_pest_*`, monthly rows are emitted when `time%end_mo == 1`, yearly rows when `time%end_yr == 1`, and average-annual rows on the final simulation day `time%end_sim == 1` ([aquifer periods](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_output.f90#L44-L99); [basin periods](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aqu_pest_output.f90#L53-L108)).

[Back to schema](aquifer-pesticide-balance.md).
