---
description: "Tile drainage from tile.gw (1 = on)"
---

# tile

**Code reference:** `gw_tile_flag` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L263), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L245)).

1 turns the process on; 0 (or a missing setting) leaves it off. When on and [tile.gw](../tile.gw/README.md) exists, groundwater above the tile drains of flagged cells flows to channels. If the file is missing, SWAT+ writes a message and sets the setting to 0 ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1006-L1092)).
