---
description: "Initial groundwater head, m"
---

# init

**Code reference:** `gw_state(i)%init` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L61), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L456)).

Groundwater head at the start of the simulation, in m (an elevation, not a depth). A value below the aquifer bottom is raised to the bottom ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L464-L466)). Boundary cells (`stat` = 2) keep this head for the whole run ([`gwflow_lateral.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_lateral.f90#L161-L163)).
