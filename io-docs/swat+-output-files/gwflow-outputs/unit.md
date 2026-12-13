---
description: "Cell index"
---

# unit

**Code reference:** `i` ([cell writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1192)).

The cell water-balance writer prints the GWFlow cell index. Only cells with `gw_state(i)%stat == 1` receive these rows; this is not the basin placeholder 1.

This is an identifier or label, with no physical unit.

[Back to the cell water-balance schema](cell-water-balance.md).
