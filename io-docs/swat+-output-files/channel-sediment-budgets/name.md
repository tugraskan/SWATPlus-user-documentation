---
description: "Object name of the SWAT-DEG channel or basin name."
---

# name

**Code reference:** `ob(iob)%name` in `sd_chanbud_*` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L335), [writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanbud_output.f90#L19-L68)); `bsn%name` in `basin_sd_chanbud_*` ([`basin_chanbud_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanbud_output.f90#L23-L68)).

In `sd_chanbud_*`, `name` is the SWAT-DEG channel object name (`ob(iob)%name`). In `basin_sd_chanbud_*`, it is the basin name (`bsn%name`).

**Unit:** None (`n/a`; blank in `.csv` units row and omitted by list-directed `.txt` units output).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
