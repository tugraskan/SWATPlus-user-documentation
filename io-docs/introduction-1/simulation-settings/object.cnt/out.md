---
description: Number of outlets in the simulation
---

# out

**Code reference:** `sp_ob%outlet` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L456)).

Number of outlet objects in the simulation (integer; Fortran struct default: `0`). Read in [`basin_read_objs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_read_objs.f90#L38). When `out > 0`, [`hyd_connect.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hyd_connect.f90#L177-L179) assigns `sp_ob1%outlet` and reads `outlet.con`.
