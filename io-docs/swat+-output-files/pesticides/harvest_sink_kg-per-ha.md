---
description: "Unpopulated harvest_sink output slot in HRU pesticide files (heading truncated from harvest_sink_kg/ha)."
---

# harvest_sink_kg

**Code reference:** `hpestb_d(j)%pest(ipest)%harvest_sink` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L25); [header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L75)).

The 15-character header declaration truncates `harvest_sink_kg/ha` to `harvest_sink_kg`. Although the field participates in the `+`, `*`, `/`, and `//` balance operators, no routine in SWAT+ `dev` (`aa4179fe`) assigns a value to `hpestb_d%pest(:)%harvest_sink`, so it remains `0.` in all reporting periods. When the pesticide database's separate `harvest_sink` switch ([database setting](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pesticide_data_module.f90#L21)) is enabled, [`pest_pl_up.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_pl_up.f90#L101-L115) removes uptake mass from soil into [uptake_kg/ha](uptake_kg-per-ha.md) while leaving this column at zero.

**Unit:** `kg/ha`.

In `hruout_pestbal_div` and `hruout_pestbal_ave`, `harvest_sink` undergoes the same daily/average-annual divisor steps as `harv_export` ([operators](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L170-L195)), though the printed value remains `0.`.

[Back to schema](hru-landscape-pesticide-balance.md).
