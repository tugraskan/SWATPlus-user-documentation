---
description: Average lignin fraction of residue (read but not used)
---

# avg\_lig\_frac

**Code reference:** `pldb(ic)%lig%lig_frac_avg` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_data_module.f90#L10), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_parm_read.f90#L73)).

Column 54. Average fraction of plant residue that is lignin (source default 0.12). *(Note: In SWAT+ dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).* The carbon model uses [ab\_lig\_frac](ab_lig_frac.md) and [bg\_lig\_frac](bg_lig_frac.md) instead.

All three lignin columns are on every line, whatever `carbon` is. With carbon off they are read but not used. With [event](../../basin-1/codes.bsn/event.md) not 0, a 55-column NAM line without lignin columns gets 0.12 ([`plant_parm_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_parm_read.f90#L77-L94)).
