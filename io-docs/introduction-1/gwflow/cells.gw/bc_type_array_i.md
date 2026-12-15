---
description: "Boundary type for this cell"
---

# bc_type_array(i)

**Code reference:** `bc_type_array(i)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L36), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L476-L478)).

Optional column 17. Boundary type of this cell; it replaces `bc_type` from [codes.gw](../codes.gw/bc_type.md) ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L476-L478)). It matters only when `stat` is 2: 2 means no flow to or from the cell, and any other value means a constant-head boundary that exchanges water with its neighbors ([`gwflow_lateral.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_lateral.f90#L63-L64)).
