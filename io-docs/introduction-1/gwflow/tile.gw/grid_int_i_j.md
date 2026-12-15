---
description: "Tile flags by row and column"
---

# grid_int(i,j)

**Code reference:** `grid_int(i,j)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L45), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1051)).

Tile flags for a structured grid: `n_rows` lines of `n_cols` values ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1049-L1059)). In this source the row-by-column arrays used here are never allocated, so this layout cannot be read. Use the per-cell [tile](tile.md) layout. This is listed in `MODEL_ISSUES.md`.
