---
description: "Number of point-of-return records for this POU"
---

# pors

**Code reference:** `pou(ipou)%pors` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_module.f90#L72), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L70)).

Number of point-of-return (POR) records immediately following the POD rows (default: `0`). Allocates `pou(ipou)%por` and POR hydrograph arrays when positive ([`water_allocation_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L76-L82)) and bounds return loops in [`wallo_return.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_return.f90#L16), [`wallo_treatment.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_treatment.f90#L61), [`wallo_use.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_use.f90#L63), and [`wallo_canal.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_canal.f90#L68).
