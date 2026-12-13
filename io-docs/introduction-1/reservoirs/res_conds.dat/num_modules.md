---
description: "Number of release modules associated with this table"
---

# num\_modules

**Code reference:** `ctbl(ictbl)%num_modules` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_conditions_module.f90#L32)).

Number of release modules associated with this condition table. SWAT+ allocates `ctbl(ictbl)%mods(num_modules)` in [`res_read_conds.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_read_conds.f90#L32-L34) and reads each module block in sequence.
