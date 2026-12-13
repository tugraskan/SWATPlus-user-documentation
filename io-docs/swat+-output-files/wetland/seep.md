---
description: "Seepage volume"
---

# seep

**Code reference:** `wet_wat_d(j)%seep` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_body_module.f90#L11)).

Seepage volume.

**Unit:** m3.

The wetland controller calculates seepage from hydraulic conductivity, wetland area, and available storage (or gets it from the GWFlow exchange routine when active) only when stored volume `wet(j)%flo > 0.` m³. Its soil saturation calculation can reduce seepage before the volume is subtracted from wetland storage. Because `wet_wat_d` is not reset daily (`!wet_wat_d(j) = wbodz` is commented out), dry days (`wet(j)%flo <= 0.`) retain and accumulate the prior day's `seep`; later soil saturation excess pushed back to storage in `swr_satexcess` does not adjust `wet_wat_d(j)%seep`. [Seepage calculation and adjustment](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wetland_control.f90#L83-L135), [GWFlow seepage](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_wetland.f90#L144), [Commented daily reset](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wetland_output.f90#L34), [Soil saturation excess](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/swr_satexcess.f90#L81-L92)

See the [reporting periods](README.md#how-to-read-the-reporting-periods) for how the writer combines daily values.

[Back to the output table](README.md).
