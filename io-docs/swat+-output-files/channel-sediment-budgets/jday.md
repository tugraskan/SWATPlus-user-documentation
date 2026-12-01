---
description: "Julian day of the year for the reporting row."
---

# jday

**Code reference:** `time%day` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L18); [writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanbud_output.f90#L19-L68)).

Day of the year (1–365, or 1–366 in leap years) on which the row is written (`time%day` at the end of each month, year, or simulation for `_mon`, `_yr`, and `_aa` rows).

**Unit:** None (`n/a`; blank in `.csv` units row and omitted by list-directed `.txt` units output).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
