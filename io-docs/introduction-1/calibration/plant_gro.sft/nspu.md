---
description: Number of HRU element-list tokens in plant_gro.sft.
---

# nspu

**Code reference:** `nspu` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pl_read_regions_cal.f90#L18), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pl_read_regions_cal.f90#L49-L54)).

Integer count of HRU element-list tokens trailing on the region line. When `nspu > 0`, [`pl_read_regions_cal.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pl_read_regions_cal.f90#L53-L54) backspaces and reads `nspu` integers into `elem_cnt`.
