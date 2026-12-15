---
description: Number of canals in the simulation
---

# can

**Code reference:** `sp_ob%canal` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L454)).

Number of canal objects in the simulation (integer; Fortran struct default: `0`). Read in [`basin_read_objs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_read_objs.f90#L38). When `can > 0`, [`hyd_connect.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hyd_connect.f90#L105-L108) sets `sp_ob1%canal` and increments the object-offset counter `nspu`, but no canal connection file is read and `sp_ob1%canal` is not referenced elsewhere in SWAT+ dev (`5d5a7a53`).
