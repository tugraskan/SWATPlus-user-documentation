---
description: "Name of the channel object or SWAT+ setup (basin outputs)"
---

# name

**Code reference:** `ob(iob)%name` ([object name](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L335)) in individual reports; `bsn%name` ([basin name](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_module.f90#L10)) in basin reports.

Object name of the channel in `channel_{day,mon,yr,aa}.{txt,csv}` ([individual writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/channel_output.f90#L29-L66)), or the basin simulation name `bsn%name` in `basin_cha_{day,mon,yr,aa}.{txt,csv}` ([basin writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_channel_output.f90#L25-L62)).

**Unit:** Unitless text identifier (the 7 blank identifier unit entries are preserved as empty fields in `.csv` but collapsed out of the list-directed `.txt` units row).

[Back to the alternate channel routing schema](alternate-channel-routing.md).
