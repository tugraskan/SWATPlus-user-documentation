---
description: "Unpopulated harvest_sink output slot in HRU pesticide files (heading truncated from harvest_sink_kg/ha)."
---

# harvest_sink_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%harvest_sink` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_ls_pesticide_module.f90#L25); [header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_ls_pesticide_module.f90#L75)).

SWAT+ dev before `bd6e42f` (including `aa4179fe`) truncated this heading to `harvest_sink_kg`. Although the field participates in the `+`, `*`, `/`, and `//` balance operators, no routine in SWAT+ `dev` (`5d5a7a53`) assigns a value to `hpestb_d%pest(:)%harvest_sink`, so it remains `0.` in all reporting periods. When the pesticide database's separate `harvest_sink` switch ([database setting](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pesticide_data_module.f90#L21)) is enabled, [`pest_pl_up.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pest_pl_up.f90#L101-L115) removes uptake mass from soil into [uptake_kg/ha](uptake_kg-per-ha.md) while leaving this column at zero.

**Unit:** `kg/ha`.

In `hruout_pestbal_div` and `hruout_pestbal_ave`, `harvest_sink` undergoes the same daily/average-annual divisor steps as `harv_export` ([operators](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_ls_pesticide_module.f90#L170-L195)), though the printed value remains `0.`.

[Back to schema](hru-landscape-pesticide-balance.md).
