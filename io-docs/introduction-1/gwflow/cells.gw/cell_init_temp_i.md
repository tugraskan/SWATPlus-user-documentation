---
description: "Initial groundwater temperature, °C"
---

# cell_init_temp(i)

**Code reference:** `cell_init_temp(i)` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L99), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L497-L499)).

Optional column 23. Initial groundwater temperature of the cell, in °C, used when `heat` is 1 in [codes.gw](../codes.gw/heat.md) ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1480)). If heat transport is on and the column is missing, the cell starts at 0 °C.
