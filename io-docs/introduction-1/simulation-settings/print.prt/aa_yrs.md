---
description: End years for average annual print intervals (not read on SWAT+ dev)
---

# aa\_yrs

**Code reference:** none on SWAT+ dev.

End years of the average-annual print intervals, entered after [aa\_int\_cnt](aa_int_cnt.md) on line five. SWAT+ dev reads only the first value of that line and ignores the rest, so these years have no effect ([`basin_print_codes_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_print_codes_read.f90#L32)).
