---
description: Number of HRUs in the simulation
---

# hru

**Code reference:** `sp_ob%hru` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L444)).

Number of Hydrologic Response Units (HRUs) in the simulation (integer; Fortran struct default: `0`). Read in [`basin_read_objs.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_read_objs.f90#L38). When `hru > 0`, [`hyd_connect.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hyd_connect.f90#L127-L129) assigns the starting HRU object index `sp_ob1%hru` and reads `hru.con`.
