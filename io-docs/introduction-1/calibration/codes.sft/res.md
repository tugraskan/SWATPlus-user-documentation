---
description: Reservoir soft-calibration flag.
---

# res

**Code reference:** `cal_codes%res` ([read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calsoft_read_codes.f90#L34), [gate](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calsoft_read_codes.f90#L39)).

Intended switch (`"y"` or `"n"`, struct default `"n"`) for reservoir soft calibration. Setting `res = "y"` activates the overall `cal_soft = "y"` gate in [`calsoft_read_codes.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calsoft_read_codes.f90#L39), but no reservoir soft-calibration routine is implemented in SWAT+ dev (`9ad57fee`).
