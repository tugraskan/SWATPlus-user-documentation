---
description: "Channel or reservoir name (or first object name in basin files) in pesticide output."
---

# name

**Code reference:** `ob(iob)%name` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L337); [channel writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cha_pesticide_output.f90#L26-L40); [reservoir writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_pesticide_output.f90#L23-L37)).

Object name (up to 16 characters) of the SD channel or reservoir in individual files. In basin files, `iob = sp_ob1%chandeg` ([basin channel writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_ch_pest_output.f90#L23-L42)) and `iob = sp_ob1%res` ([basin reservoir writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_res_pest_output.f90#L23-L42)), so basin rows print the first channel's or first reservoir's name rather than a basin label.

**Unit:** none (object name).

Written in both TXT and CSV formats across all four reporting periods.

[Back to schema](channel-reservoir-pesticide-balance.md).
