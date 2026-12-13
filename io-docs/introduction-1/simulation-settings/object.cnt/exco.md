---
description: Number of export coefficients in the simulation
---

# exco

**Code reference:** `sp_ob%exco` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L452)).

Number of export-coefficient objects in the simulation (integer; Fortran struct default: `0`). Read in [`basin_read_objs.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_read_objs.f90#L38). When `exco > 0`, [`hyd_connect.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hyd_connect.f90#L166-L168) assigns `sp_ob1%exco` and reads `exco.con`.
