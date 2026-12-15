---
description: "Aquifer thickness, m"
---

# thck

**Code reference:** `gw_state(i)%thck` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L56), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L451)).

Aquifer thickness, in m. The aquifer bottom is $z - b$, where $z$ is [elev](elev.md) and $b$ is this value ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L461)). Saturated thickness is the head minus the bottom; it is 0 when the head is at or below the bottom, and then no ET or pumping is taken from the cell.
