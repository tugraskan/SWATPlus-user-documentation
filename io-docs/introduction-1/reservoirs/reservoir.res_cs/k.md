---
description: "Record number"
---

# k

**Code reference:** `k` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_read_salt_cs.f90#L19)).

The leading integer identifier on this data row. In [`res_read_salt_cs.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_read_salt_cs.f90#L40-L43), SWAT+ reads this integer into `ires` to index `res_dat_c_cs(ires)` (matching reservoir records in [**reservoir.res**](../reservoir.res/)), then backspaces and re-reads it into `k`.
