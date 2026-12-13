---
description: "Configured cell GIS identifier"
---

# gis_id

**Code reference:** `cell_gis_id(i)` ([cell writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1192)).

The writer sets local `gis_id = cell_gis_id(i)`, then prints it. This identifier can differ from the cell index in `unit`.

This is an identifier or label, with no physical unit.

[Back to the cell water-balance schema](cell-water-balance.md).
