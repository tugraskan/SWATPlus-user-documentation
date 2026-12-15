---
description: Number of channels in the simulation
---

# cha

**Code reference:** `sp_ob%chan` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L449)).

Number of standard channel objects in the simulation (integer; Fortran struct default: `0`). Read in [`basin_read_objs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_read_objs.f90#L38). When `cha > 0`, [`hyd_connect.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hyd_connect.f90#L150-L153) assigns `sp_ob1%chan`, reads `channel.con`, and reads overbank data.
