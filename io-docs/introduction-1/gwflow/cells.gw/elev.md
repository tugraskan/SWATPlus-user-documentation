---
description: "Ground-surface elevation, m"
---

# elev

**Code reference:** `gw_state(i)%elev` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L55), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L450)).

Ground-surface elevation of the cell, in m. It is the top of the aquifer: the bottom is $z - b$, where $b$ is [thck](thck.md) ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L461)). It is also the reference surface for groundwater ET ([exdp](exdp.md)), saturation-excess flow, soil transfer, tile drain depth and floodplain stage. For reservoir exchange, the elevation of the reservoir's own cell is used as the reservoir head ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1139)).
