---
description: "Aquifer thickness, m"
---

# thck

**Code reference:** `gw_state(i)%thck` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L56), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L451)).

Aquifer thickness, in m. The aquifer bottom is $z - b$, where $z$ is [elev](elev.md) and $b$ is this value ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L461)). Saturated thickness is the head minus the bottom; it is 0 when the head is at or below the bottom, and then no ET or pumping is taken from the cell.
