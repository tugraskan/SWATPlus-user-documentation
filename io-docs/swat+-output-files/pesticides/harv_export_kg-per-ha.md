---
description: "Pesticide exported with harvested plant material in HRU output (heading truncated from harv_export_kg/ha)."
---

# harv_export_kg/

**Code reference:** `hpestb_d(j)%pest(ipest)%harv_export` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L24); [header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L74)).

Pesticide removed with harvested plant material by the biomass, grain, or tuber harvest routines. Biomass and tuber harvest also add remaining internal plant pesticide routed to the terminal sink when enabled ([biomass harvest](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_harvbiomass.f90#L58-L96), [grain harvest](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_harvgrain.f90#L65-L78), [tuber harvest](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/mgt_harvtuber.f90#L69-L96)). The 15-character header declaration truncates `harv_export_kg/ha` to `harv_export_kg/`.

**Unit:** `kg/ha`.

Unlike flux columns that report period totals, `hruout_pestbal_div` divides `harv_export` by calendar month length in `_mon` and by `time%day_end_yr` in `_yr`, and `hruout_pestbal_ave` divides it a second time by `time%days_prt` in `_aa` after [`hru_pesticide_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_pesticide_output.f90#L85-L86) divides by `time%yrs_prt` ([division and averaging operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L169-L194)). In `basin_ls_pest_*`, values are unweighted HRU sums and `bpestb_y` carries across years without reset ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
