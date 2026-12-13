---
description: "Object name of the SWAT-DEG channel or basin name."
---

# name

**Code reference:** `ob(iob)%name` in `sd_chanbud_*` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L337), [writes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_chanbud_output.f90#L19-L68)); `bsn%name` in `basin_sd_chanbud_*` ([`basin_chanbud_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_chanbud_output.f90#L23-L68)).

In `sd_chanbud_*`, `name` is the SWAT-DEG channel object name (`ob(iob)%name`). In `basin_sd_chanbud_*`, it is the basin name (`bsn%name`).

**Unit:** None (`n/a`; blank in `.csv` units row and omitted by list-directed `.txt` units output).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
