---
description: "Object name of the SWAT-DEG channel or basin name."
---

# name

**Code reference:** `ob(iob)%name` in `sd_chanbud_*` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L337), [writes](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_chanbud_output.f90#L19-L68)); `bsn%name` in `basin_sd_chanbud_*` ([`basin_chanbud_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_chanbud_output.f90#L23-L68)).

In `sd_chanbud_*`, `name` is the SWAT-DEG channel object name (`ob(iob)%name`). In `basin_sd_chanbud_*`, it is the basin name (`bsn%name`).

**Unit:** None (`n/a`; blank in `.csv` units row and omitted by list-directed `.txt` units output).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
