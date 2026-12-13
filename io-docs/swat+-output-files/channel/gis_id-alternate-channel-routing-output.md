---
description: "Object ID in GIS"
---

# gis_id

**Code reference:** `ob(iob)%gis_id` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L357)) in individual reports; literal `1` ([basin writes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_channel_output.f90#L25-L62)) in basin reports.

GIS object identifier from the spatial object table (`connect` files) in `channel_{day,mon,yr,aa}.{txt,csv}` ([individual writes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/channel_output.f90#L29-L66)), or hardcoded `1` for the basin-wide aggregate row in `basin_cha_{day,mon,yr,aa}.{txt,csv}`.

**Unit:** Unitless identifier (the 7 blank identifier unit entries are preserved as empty fields in `.csv` but collapsed out of the list-directed `.txt` units row).

[Back to the alternate channel routing schema](alternate-channel-routing.md).
