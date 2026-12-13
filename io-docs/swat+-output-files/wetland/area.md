---
description: "Wetland surface area"
---

# area

**Code reference:** `wet_wat_d(j)%area_ha` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_body_module.f90#L8)).

Wetland surface area.

**Unit:** ha.

The daily record starts with the full HRU area. With positive stored volume, the controller applies a surface-area fraction for ordinary wetlands. Paddy areas retain the full HRU area. Monthly output averages daily areas over the calendar month length, yearly output sums the completed monthly mean areas without dividing by 12 (yielding roughly 12 times the mean area for a full year and omitting a final partial month), and average annual divides those yearly values by `time%yrs_prt`. [Area assignment](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wetland_control.f90#L59), [Surface-area fraction](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wetland_control.f90#L83-L97), [Reporting calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wetland_output.f90#L37-L82)

[Back to the output table](README.md).
