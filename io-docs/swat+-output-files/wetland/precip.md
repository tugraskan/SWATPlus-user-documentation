---
description: "Precipitation volume"
---

# precip

**Code reference:** `wet_wat_d(j)%precip` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_body_module.f90#L9)).

Precipitation volume.

**Unit:** m3.

Daily precipitation volume is precipitation in mm multiplied by the full HRU area in ha and a factor of 10. It is calculated before the surface-area fraction is applied to the reported wetland area. [Precipitation calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wetland_control.f90#L75)

See the [reporting periods](README.md#how-to-read-the-reporting-periods) for how the writer combines daily values.

[Back to the output table](README.md).
