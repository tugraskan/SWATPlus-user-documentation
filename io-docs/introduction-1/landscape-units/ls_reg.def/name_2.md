---
description: "Record name"
---

# name

**Code reference:** `lsu_reg(i)%name` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calibration_data_module.f90#L194), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reg_read_elements.f90#L106)).

Landscape region name (`character(len=16)`, struct default `"basin"`). Note that [`reg_read_elements.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reg_read_elements.f90#L1-L205) is never called in SWAT+ dev (`9ad57fee`).

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
