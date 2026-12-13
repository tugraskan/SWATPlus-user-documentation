---
description: "Tile depth for this cell, m"
---

# cell_tile_depth_over(i)

**Code reference:** `cell_tile_depth_over(i)` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L194), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L479-L482)).

Optional column 18. Depth of the tile drain below the ground surface, in m. It replaces `tile_depth_val` from [tile.gw](../tile.gw/tile_depth_val.md) for this cell ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1025-L1029)). It is used only when tile drainage is on and the cell is flagged as tiled.
