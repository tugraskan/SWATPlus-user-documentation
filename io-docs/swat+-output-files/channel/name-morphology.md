---
description: "Name of the channel object or SWAT+ setup (basin outputs)"
---

# name

**Code reference:** `ob(iob)%name` ([object name](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L335)) in individual reports; `bsn%name` ([basin name](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_module.f90#L10)) in basin reports.

Object name of the channel in `channel_sdmorph_{day,mon,yr,aa}.{txt,csv}` ([individual writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_chanmorph_output.f90#L20-L68)), or the basin simulation name `bsn%name` in `basin_sd_chamorph_{day,mon,yr,aa}.{txt,csv}` ([basin writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_chanmorph_output.f90#L25-L70)).

**Unit:** Unitless text identifier (the 7 blank identifier unit entries are preserved as empty fields in `.csv` but collapsed out of the list-directed `.txt` units row).

[Back to the SD channel morphology schema](sd-channel-morphology.md).
