---
description: "Diversion canal that supplies the pond"
---

# canal

**Code reference:** `gw_pond_info(i)%canal` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L396), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L2078)).

Number of the diversion canal the pond's daily diversion is taken from; 0 for none. It is used only when `chan` is 0, and only when the canal has water in storage; the diversion is limited to that storage ([`gwflow_pond.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_pond.f90#L151-L163)).
