---
description: "Calendar year (time%yrc), or printed years (time%yrs_prt) in ru_aa"
---

# yr

**Code reference:** `time%yrc` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_module.f90#L21)) and `time%yrs_prt` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_module.f90#L37); [`ru_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ru_output.f90#L23-L61)).

In `ru_day`, `ru_mon`, and `ru_yr`, `yr` reports the four-digit calendar year `time%yrc` when the record is written.

In `ru_aa`, the `yr` column instead prints `time%yrs_prt` (the fractional number of post-skip simulated years computed in [`time_control.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_control.f90#L177-L190), e.g., `1` for a full non-leap year or `0.5479` for a 200-day run; `ru_aa.txt` formats it with `1x` integer/real list output via the same shared column slot).

This identifier column has no physical unit (`n/a` in `ru_day`/`ru_mon`/`ru_yr`; printed years `yr` in `ru_aa`).

[Back to the output table](README.md).
