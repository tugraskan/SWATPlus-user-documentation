---
description: "Drain area per cell, m²"
---

# tile_drain_area_val

**Code reference:** `tile_drain_area_val` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L107), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1017)).

Drain area, in m², for every cell; [cells.gw](../cells.gw/cell_tile_area_over_i.md) can replace it per cell ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1019-L1029)). It is $A_{d}$ in the outflow formula on [tile_depth_val](tile_depth_val.md).
