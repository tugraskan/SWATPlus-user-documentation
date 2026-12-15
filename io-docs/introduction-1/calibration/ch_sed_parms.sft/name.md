---
description: Parameter name in ch_sed_parms.sft.
---

# name

**Code reference:** `ch_prms(i)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calibration_data_module.f90#L71), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_parms_cal.f90#L34)).

Channel sediment parameter identifier (up to 16 characters, struct default `""`). In SWAT+ dev (`5d5a7a53`), only `ch_prms(1)%name` is read for output and written directly to `hru-new.cal` at [`calsoft_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calsoft_control.f90#L159); no calibration adjustment routine updates channel parameters using this field.
