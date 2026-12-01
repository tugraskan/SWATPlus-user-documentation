---
description: "Internal plant pesticide returned to surface soil by biomass clipping and tuber harvest in HRU output (kg/ha)."
---

# kill_ret_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%kill_ret` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L26)).

Daily sum of internal plant pesticide returned to surface soil layer 1 by the biomass clipping and tuber harvest routines when the pesticide is not a terminal plant sink ([biomass clipping](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_harvbiomass.f90#L77-L95); [tuber residue](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_harvtuber.f90#L85-L95)). The ordinary plant-kill routine returns foliar and internal pesticide to surface soil without incrementing `kill_ret` ([ordinary plant kill](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_killop.f90#L58-L64)).

**Unit:** `kg/ha`.

Like the two harvest columns, `hruout_pestbal_div` divides `kill_ret` by calendar month length in `_mon` and by `time%day_end_yr` in `_yr`, and `hruout_pestbal_ave` divides it by `time%days_prt` in `_aa` after [`hru_pesticide_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_pesticide_output.f90#L85-L86) divides by `time%yrs_prt` ([division and averaging operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L171-L196)). In `basin_ls_pest_*`, values are unweighted HRU sums and `bpestb_y` is not reset at year-end ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
