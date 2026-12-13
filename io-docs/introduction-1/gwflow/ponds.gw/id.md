---
description: "Pond number"
---

# id

**Code reference:** `gw_pond_info(i)%id` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L394), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L2075)).

Pond number. [pond_cell.gw](../pond_cell.gw/dum_id.md) refers to ponds by this number ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L2113-L2115)). Diversions in `pond_div.gw` are matched by position instead, in the order of this file.
