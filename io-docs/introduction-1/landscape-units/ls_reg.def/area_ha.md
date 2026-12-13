---
description: "Region area"
---

# area\_ha

**Code reference:** `lsu_reg(i)%area_ha` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calibration_data_module.f90#L195), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reg_read_elements.f90#L106)).

Landscape region area in hectares (`real`, `ha`, struct default `0.0`). Note that [`reg_read_elements.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reg_read_elements.f90#L1-L205) is never called in SWAT+ dev (`9ad57fee`).

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
