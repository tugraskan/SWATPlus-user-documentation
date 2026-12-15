---
description: "Area of the LSU–cell intersection, m²"
---

# poly_area

**Code reference:** `poly_area` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L155), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L2235)).

Area of the intersection between the LSU and the cell, in m². Divided by [lsu_area](lsu_area.md), it gives the cell's share of the LSU's recharge and ET ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L2242), [`gwflow_gwet.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_gwet.f90#L46-L47)).
