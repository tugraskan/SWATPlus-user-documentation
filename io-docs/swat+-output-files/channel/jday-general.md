---
description: "Julian Day"
---

# jday

**Code reference:** `time%day` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L18)).

1-based Julian day of the calendar year (`1`–`365`, or `366` in leap years) on the reporting date. In `channel_sd_{day,mon,yr,aa}.{txt,csv}` (and `channel_sd_subday.txt`) ([individual writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L33-L115)) and `basin_sd_cha_{day,mon,yr,aa}.{txt,csv}` ([basin writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L34-L95)), daily rows record the simulation day, monthly rows record the last day of each calendar month (`time%end_mo == 1`), yearly rows record the last day of each simulation year (`time%end_yr == 1`), and average-annual rows record the final simulation day (`time%end_sim == 1`).

**Unit:** Unitless calendar field (the 10 blank unit entries (7 leading identifiers and 3 `null` temperature slots) are preserved as empty fields in `.csv` but collapsed out of the list-directed `.txt` units row).

[Back to the SD channel general schema](sd-channel-general.md).
