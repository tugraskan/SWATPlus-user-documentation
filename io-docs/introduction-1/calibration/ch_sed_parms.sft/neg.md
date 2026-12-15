---
description: Negative change limit in ch_sed_parms.sft.
---

# neg

**Code reference:** `ch_prms(i)%neg` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calibration_data_module.f90#L74), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_parms_cal.f90#L34)).

Intended lower limit constraining downward parameter adjustments during channel sediment soft calibration (struct default `0.`).

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
