---
description: Description of the plant
---

# description

**Code reference:** `pldb(ic)%desc` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_data_module.f90#L99)).

Column 58, the last column. Free-text description, up to 45 characters. It is read as a single list-directed value, so quote it if it contains spaces or commas; otherwise only the first word is kept. No routine uses it in the simulation. In a 55-column NAM line (accepted only when [event](../../basin-1/codes.bsn/event.md) in codes.bsn is not 0), it is column 55.

The plant class used by `pl_class` calibration conditions is now the [vclass](vclass.md) column ([`plant_parm_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_parm_read.f90#L105-L107)). Before swatplus #387 it was an extra column after the description, read only when `event` was not 0.
