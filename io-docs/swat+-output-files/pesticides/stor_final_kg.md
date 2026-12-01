---
description: "Aquifer pesticide storage at the end of the reporting period (kg)."
---

# stor_final_kg

**Code reference:** `aqupst_d(j)%pest(ipest)%stor_final` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_module.f90#L14); [after-export snapshot](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L366-L378)).

Aquifer pesticide mass recorded immediately after subtracting daily `sol_flo + sol_perc` at the end of that pesticide's iteration in [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L366-L378). For a daughter pesticide processed before its parent in the pesticide list, parent decay later in the same loop adds daughter mass to live `cs_aqu` after `stor_final` has already been captured.

**Unit:** `kg`.

For monthly, yearly, and average-annual rows, both `aquifer_pest_*` and `basin_aqu_pest_*` overwrite `stor_final` with the daily snapshot from the reporting date (`time%end_mo == 1`, `time%end_yr == 1`, or `time%end_sim == 1`; [individual writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_output.f90#L48-L91); [basin writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aqu_pest_output.f90#L57-L100)).

[Back to schema](aquifer-pesticide-balance.md).
