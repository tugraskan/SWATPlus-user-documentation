---
description: Name of the watershed
---

# name

**Code reference:** `bsn%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_module.f90#L10)).

Name of the watershed (`character(len=25)`; Fortran struct default: `""`). SWAT+ reads this value as the first field of the `bsn` record in [`basin_read_objs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_read_objs.f90#L38) and echoes it to output file header banners and basin summary rows (for example, [`basin_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_output.f90#L72)).
