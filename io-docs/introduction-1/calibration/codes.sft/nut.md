---
description: Land-phase nutrient soft-calibration flag.
---

# nut

**Code reference:** `cal_codes%nut` ([read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calsoft_read_codes.f90#L34), [gate](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calsoft_read_codes.f90#L39)).

Intended switch (`"y"` or `"n"`, struct default `"n"`) for land-phase nutrient soft calibration. Setting `nut = "y"` activates the overall `cal_soft = "y"` soft-calibration gate in [`calsoft_read_codes.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calsoft_read_codes.f90#L39), but no land-phase nutrient soft-calibration routine is implemented in SWAT+ dev (`5d5a7a53`).
