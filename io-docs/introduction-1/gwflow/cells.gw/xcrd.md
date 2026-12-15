---
description: "x coordinate of the cell centroid, m"
---

# xcrd

**Code reference:** `gw_state(i)%xcrd` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L58), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L457)).

x coordinate of the cell centroid, in m, in a projected coordinate system. Together with [ycrd](ycrd.md) it gives the distance between neighboring cells for the head gradient ([`gwflow_lateral.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_lateral.f90#L92-L95)), the nearest active cell for each boundary cell ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L557-L577)) and the nearest channel cell for saturation-excess and tile flow ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L884-L905)).
