---
description: "Number of regions"
---

# mreg

**Code reference:** `mreg` -> `db_mx%res_reg` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_read_elements.f90#L19), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_read_elements.f90#L85), [stored](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_read_elements.f90#L118)).

Total number of reservoir regions defined in [`res_reg.def`](README.md) (`integer`, dimensionless, default `0`), stored in `db_mx%res_reg`.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
