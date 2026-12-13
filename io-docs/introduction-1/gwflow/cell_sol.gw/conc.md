---
description: "Initial solute concentration, g/m³"
---

# conc

**Code reference:** `gwsol_state(i)%solute(s)%conc` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L509), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1704)).

Initial concentration of each solute in the cell's groundwater, in g/m³, in solute order. The initial mass of active cells is ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L2353-L2367)):

$$m = A \, (h - z_{\text{bot}}) \, S_{y} \, C$$

where $A$ is the cell area, $h$ the initial head, $z_{\text{bot}}$ the aquifer bottom, $S_{y}$ the specific yield and $C$ this value.
