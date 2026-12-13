---
description: "Neighbor cell number"
---

# neighbor_cell_id

**Code reference:** `cell_con(i)%cell_id(j)` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L248), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L523-L525)).

Number of a cell that exchanges water with this one. Lateral flow, solute advection and dispersion, and heat conduction are computed for each listed pair ([`gwflow_lateral.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_lateral.f90#L56-L99)). Connections are not made two-way automatically: list each cell in its neighbor's line as well. Cells around a reservoir cell exchange water with the reservoir through these lists ([`gwflow_reservoir.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_reservoir.f90#L44-L51)).
