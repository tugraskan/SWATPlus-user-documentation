---
description: "Cell number; must equal the line's position"
---

# cell_id

**Code reference:** `cell_id_in` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L190), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L516)).

Cell number. It must equal the line's position among the data lines; otherwise SWAT+ writes "row out of order" to the GWFlow record file and stops ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L516-L520)).
