---
description: "Number of place-of-use (POU) records"
---

# imax

**Code reference:** `imax / db_mx%wallo_pou` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L19), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L45-L46)).

Total number of place-of-use (POU) records in `place_of_use.wro` (stored in `db_mx%wallo_pou`). It allocates the `pou`, `poud_met`–`poua_met`, and `poud_om`–`poua_om` arrays in [`water_allocation_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_read.f90#L49-L57) and bounds daily POU loops in [`wallo_start_day.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_start_day.f90#L34,L95,L128), [`wallo_control.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_control.f90#L43,L57), and [`time_control.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_control.f90#L376).
