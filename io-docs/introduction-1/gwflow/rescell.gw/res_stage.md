---
description: "Reservoir stage; not used"
---

# res_stage

**Code reference:** `res_stage` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L112), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1132)).

Reservoir stage for the connection, in m. SWAT+ reads it but does not store or use it; the reservoir head is the ground elevation of `res_cell` ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L1132-L1139)). *(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).* This is listed in `MODEL_ISSUES.md`.
