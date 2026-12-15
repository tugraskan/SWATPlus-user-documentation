---
description: "Sediment storage in the reservoir"
---

# sed_stor

**Code reference:** `res(j)%sed` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L35)).

Bulk sediment remaining in storage after the active release and settling calculations. On the decision-table branch (`rel_tbl == "d"`), the calculation deducts the estimated export before the water balance caps release. A later low-volume reset (`wbody%flo < 1.e-6`) can clear the stored mass. [Settling](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_sediment.f90#L17-L59), [Water balance](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_control.f90#L161-L214)

**Unit:** tons.

Storage values are snapshots on the reporting date. See [sediment and particle sizes](README.md#sediment-and-particle-sizes).

[Back to the output table](README.md).
