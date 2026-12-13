---
description: Julian day to start printing output (for daily printing only)
---

# day\_start

**Code reference:** `pco%day_start` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_module.f90#L159)).

Julian day (`1–366`; Fortran struct default: `0`) to start daily output printing. If set to `0`, [`basin_print_codes_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_print_codes_read.f90#L785) resets `pco%day_start = 1`.

In [`time_control.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_control.f90#L195), `pco%day_print` becomes `"y"` once `time%day >= pco%day_start` and `time%yrc >= pco%yrc_start`. This setting only gates daily output printing, not monthly, yearly, or average-annual outputs.
