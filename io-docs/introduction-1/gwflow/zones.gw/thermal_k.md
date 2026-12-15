---
description: "Thermal conductivity, J/(day·m·°C)"
---

# thermal_K

**Code reference:** `zones_Kt(i)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L98), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L403)).

Thermal conductivity of the aquifer, in J/(day·m·°C), used only when `heat` is 1 in [codes.gw](../codes.gw/heat.md). It is an optional sixth column; a missing value or `null` gives 0 ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L402-L404)). Each cell takes the value of its `K_zone` (not its `Sy_zone`) ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L460), [`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1479)). Heat conduction between neighbors uses the harmonic mean of the two cells' values ([`gwflow_heat.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_heat.f90#L94-L96)).
