---
description: "Name of the channel object or SWAT+ setup (basin outputs)"
---

# name

**Code reference:** `ob(iob)%name` ([object name](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L337)) in individual reports; `bsn%name` ([basin name](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_module.f90#L10)) in basin reports.

Object name of the channel in `channel_sd_{day,mon,yr,aa}.{txt,csv}` (and `channel_sd_subday.txt`) ([individual writes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_output.f90#L33-L115)), or the basin simulation name `bsn%name` in `basin_sd_cha_{day,mon,yr,aa}.{txt,csv}` ([basin writes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_sdchannel_output.f90#L34-L95)).

**Unit:** Unitless text identifier (the 10 blank unit entries (7 leading identifiers and 3 temperature slots) are preserved as empty fields in `.csv` but collapsed out of the list-directed `.txt` units row).

[Back to the SD channel general schema](sd-channel-general.md).
