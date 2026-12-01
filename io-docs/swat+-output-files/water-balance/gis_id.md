---
description: "GIS identifier"
---

# gis_id

**Code reference:** `"       1"` ([basin](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_output.f90#L72)), `ob(iob)%gis_id` ([HRU](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L37-L61), [LSU](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/lsu_output.f90#L36-L72), [HRU-LTE](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_output.f90#L14-L24)).

GIS identifier for the reported object: `ob(iob)%gis_id` for HRU and HRU-LTE, `ob(sp_ob1%ru + ilsu - 1)%gis_id` for landscape units (computed inside the element loop, so an empty LSU retains the prior `iob`), and `"       1"` for basin output.

**Unit:** n/a (blank in the units row).

[Back to the output table](README.md).
