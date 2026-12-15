---
description: "Large aggregates outflow slot, left at zero by the wetland controller"
---

# lag_out

**Code reference:** `wet_out_d(j)%lag` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L49)).

The wetland controller initializes the large aggregates outflow slot to zero and leaves it at zero through settling and flushing. Bulk sediment export is available separately in [sed_out](sed_out.md). [Outflow initialization](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wetland_control.f90#L62), [Bulk sediment calculations](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_sediment.f90#L17-L61)

**Unit:** tons.

See [sediment and particle sizes](README.md#sediment-and-particle-sizes) and [reporting periods](README.md#how-to-read-the-reporting-periods).

[Back to the output table](README.md).
