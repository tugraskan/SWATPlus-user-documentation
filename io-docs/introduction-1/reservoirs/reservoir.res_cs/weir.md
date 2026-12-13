---
description: "Weir input name linked to this reservoir (not used)"
---

# weir

**Code reference:** `res_dat_c_cs(ires)%weir` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_data_module.f90#L19)).

Character name parsed into `res_dat_c_cs(ires)%weir` by [`res_read_salt_cs.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_read_salt_cs.f90#L43). `res_dat%weir` is never assigned or read during simulation; reservoir weir releases are instead linked through [**res\_rel.dtl**](../../decision-tables/res_rel.dtl/).

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
