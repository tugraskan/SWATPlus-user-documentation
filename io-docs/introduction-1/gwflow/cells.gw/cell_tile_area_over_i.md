---
description: "Tile drain area for this cell, m²"
---

# cell_tile_area_over(i)

**Code reference:** `cell_tile_area_over(i)` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L194), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L483-L486)).

Optional column 19. Drain area, in m², used in the tile outflow formula for this cell; it replaces `tile_drain_area_val` from [tile.gw](../tile.gw/tile_drain_area_val.md) ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1025-L1029)). It is used only when tile drainage is on and the cell is flagged as tiled.
