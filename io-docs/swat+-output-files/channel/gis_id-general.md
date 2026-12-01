---
description: "Object ID in GIS"
---

# gis_id

**Code reference:** `ob(iob)%gis_id` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L355)) in individual reports; literal `1` ([basin writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_sdchannel_output.f90#L34-L95)) in basin reports.

GIS object identifier from the spatial object table (`connect` files) in `channel_sd_{day,mon,yr,aa}.{txt,csv}` (and `channel_sd_subday.txt`) ([individual writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_output.f90#L33-L115)), or hardcoded `1` for the basin-wide aggregate row in `basin_sd_cha_{day,mon,yr,aa}.{txt,csv}`.

**Unit:** Unitless identifier (the 10 blank unit entries (7 leading identifiers and 3 `null` temperature slots) are preserved as empty fields in `.csv` but collapsed out of the list-directed `.txt` units row).

[Back to the SD channel general schema](sd-channel-general.md).
