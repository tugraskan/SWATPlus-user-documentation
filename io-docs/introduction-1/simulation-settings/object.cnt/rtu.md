---
description: Number of routing units in the simulation
---

# rtu

**Code reference:** `sp_ob%ru` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L446)).

Number of routing units in the simulation (integer; Fortran struct default: `0`). Read in [`basin_read_objs.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_read_objs.f90#L38). When `rtu > 0`, [`hyd_connect.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hyd_connect.f90#L137-L141) assigns `sp_ob1%ru` and reads `rout_unit.con`, routing-unit definitions, and routing-unit elements.
