---
description: "Number of groundwater cells"
---

# ncell

**Code reference:** `ncell` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L6), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L236)).

Number of groundwater cells. SWAT+ reads exactly this many rows from [cells.gw](../cells.gw/README.md) and [cellcon.gw](../cellcon.gw/README.md), and sizes every cell array with it ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L410-L435), [`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L505-L511)). Unstructured per-cell lists in other files (for example tile flags and `cell_sol.gw`) also have `ncell` rows.
