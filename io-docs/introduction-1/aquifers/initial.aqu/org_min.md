---
description: Intended pointer to an organic-mineral water initialization record (read but not used in dev 9ad57fee)
---

# org\_min

**Code reference:** `aqu_init_dat_c(iaqu)%org_min` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aquifer_module.f90#L77)).

Intended pointer to an organic-mineral water initialization record in [om\_water.ini](../../initialization/om_water.ini/). [`aqu_read_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_read_init.f90#L53) reads it, but nothing uses it afterward. Initial aquifer nutrients come from [no3\_n](../aquifer.aqu/no3_n.md) and [sol\_p](../aquifer.aqu/sol_p.md) in **aquifer.aqu**. The separate `initial.aqu_cs` record type has no `org_min` field.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
