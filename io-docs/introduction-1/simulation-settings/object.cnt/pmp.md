---
description: Number of pumps in the simulation
---

# pmp

**Code reference:** `sp_ob%pump` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L453)).

Number of pump objects in the simulation (integer; Fortran struct default: `0`). Read in [`basin_read_objs.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_read_objs.f90#L38). When `pmp > 0`, [`hyd_connect.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hyd_connect.f90#L109-L112) sets `sp_ob1%pump` and increments the object-offset counter `nspu`, but no pump connection file is read and `sp_ob1%pump` is not referenced elsewhere in SWAT+ main (`6f515368`) and dev (`aa4179fe`).
