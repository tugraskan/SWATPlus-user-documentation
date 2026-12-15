---
description: "Tile drainage from tile.gw (1 = on)"
---

# tile

**Code reference:** `gw_tile_flag` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L263), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L245)).

1 turns the process on; 0 (or a missing setting) leaves it off. When on and [tile.gw](../tile.gw/README.md) exists, groundwater above the tile drains of flagged cells flows to channels. If the file is missing, SWAT+ writes a message and sets the setting to 0 ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1006-L1092)).
