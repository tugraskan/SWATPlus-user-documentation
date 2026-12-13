---
description: Name of the watershed
---

# name

**Code reference:** `bsn%name` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_module.f90#L10)).

Name of the watershed (`character(len=25)`; Fortran struct default: `""`). SWAT+ reads this value as the first field of the `bsn` record in [`basin_read_objs.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_read_objs.f90#L38) and echoes it to output file header banners and basin summary rows (for example, [`basin_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_output.f90#L72)).
