---
description: "Name of the object or SWAT+ setup (basin outputs)"
---

# name

**Code reference:** `ob(iob)%name` ([individual writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_output.f90#L23); [basin writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_recall_output.f90#L23)).

Name of the object or SWAT+ setup (basin outputs).

This identifier has no physical unit.

Individual recall records write six identifying values. Basin records write five: `jday`, `mon`, `day`, `yr`, and the basin `name`, followed directly by the hydrograph. The [family warning](README.md) documents CSV-specific shifts.

[Back to the Individual Recall schema](individual-recall.md); [Basin Recall schema](basin-recall.md).
