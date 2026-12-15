---
description: Number of herds in the simulation (not used)
---

# hrd

**Code reference:** `sp_ob%herd` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L459)).

Number of herd objects in the simulation (integer; Fortran struct default: `0`). Read as part of `sp_ob` in [`basin_read_objs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_read_objs.f90#L38).

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
