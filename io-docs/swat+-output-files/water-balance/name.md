---
description: "Spatial-object name; basin name for basin output"
---

# name

**Code reference:** `bsn%name` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_module.f90#L10)), `ob(iob)%name` ([HRU](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_output.f90#L61), [HRU-LTE](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_output.f90#L24)), `lsu_out(ilsu)%name` ([LSU](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/lsu_output.f90#L81)).

Name of the spatial object: `ob(iob)%name` for HRUs and HRU-LTEs, `lsu_out(ilsu)%name` from `ls_unit.def` for landscape units, and `bsn%name` for basin outputs.

**Unit:** n/a (blank in the units row).

[Back to the output table](README.md).
