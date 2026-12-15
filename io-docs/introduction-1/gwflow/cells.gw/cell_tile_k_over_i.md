---
description: "Tile conductivity for this cell"
---

# cell_tile_K_over(i)

**Code reference:** `cell_tile_K_over(i)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L194), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L487-L490)).

Optional column 20. Tile conductivity for this cell; it replaces `tile_K_val` from [tile.gw](../tile.gw/tile_k_val.md) ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1025-L1029)). It is used only when tile drainage is on and the cell is flagged as tiled.
