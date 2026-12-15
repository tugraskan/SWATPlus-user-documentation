---
description: "Stored large aggregates"
---

# lag_stor

**Code reference:** `wet(j)%lag` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L49)).

Large aggregates retained in the storage hydrograph. The settling routine clears the size classes when bulk sediment concentration exceeds the equilibrium threshold. A low remaining water volume clears the entire storage hydrograph. [Sediment storage](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_sediment.f90#L17-L53)

**Unit:** tons.

See [sediment and particle sizes](README.md#sediment-and-particle-sizes) and [reporting periods](README.md#how-to-read-the-reporting-periods).

[Back to the output table](README.md).
