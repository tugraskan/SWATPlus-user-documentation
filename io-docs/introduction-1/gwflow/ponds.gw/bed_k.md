---
description: "Pond-bed seepage rate, m/day"
---

# bed_k

**Code reference:** `gw_pond_info(i)%bed_k` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L401), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L2080)).

Seepage rate through the pond bed, in m/day. Each active cell under the pond receives ([`gwflow_pond.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_pond.f90#L249-L256)):

$$Q = K \, A_{c}$$

where $A_{c}$ is the connection area from [pond_cell.gw](../pond_cell.gw/dum4.md), limited to the water left in the pond. The calibration parameter `pond_bed_K` changes it for all ponds ([`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cal_parm_select.f90#L1120-L1124)).
