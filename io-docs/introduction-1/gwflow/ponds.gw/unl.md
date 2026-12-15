---
description: "1 = supplied from outside the model"
---

# unl

**Code reference:** `gw_pond_info(i)%unl` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L397), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L2079)).

1 means the daily diversion comes from outside the model and is added in full ([`gwflow_pond.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_pond.f90#L189-L190)). It is used only when `chan` and `canal` are both 0. Solutes enter at the concentrations in [unl_conc](unl_conc_j.md).
