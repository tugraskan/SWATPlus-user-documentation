---
description: Four-digit calendar year printed in SWAT+ landscape losses output files.
---

# yr

**Code reference:** [`time_module.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_module.f90#L21), [`hru_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_output.f90#L81)

Four-digit calendar year (`time%yrc`) on which the record is written. For monthly, yearly, and average-annual outputs, this column records the calendar year at write time (`time%end_mo == 1`, `time%end_yr == 1`, or `time%end_sim == 1`).
