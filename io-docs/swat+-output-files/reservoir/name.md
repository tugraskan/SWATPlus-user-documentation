---
description: "Name of the object or SWAT+ setup (basin outputs)"
---

# name

**Code reference:** `ob(iob)%name` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L337)).

Name of the object or SWAT+ setup (basin outputs).

This field has no physical unit in the output table.

Individual files write the reservoir object name. Basin files write the configured basin name. [Individual writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_output.f90#L20), [Basin writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_reservoir_output.f90#L39)

[Back to the output table](README.md).
