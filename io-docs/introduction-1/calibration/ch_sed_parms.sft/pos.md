---
description: Positive change limit in ch_sed_parms.sft.
---

# pos

**Code reference:** `ch_prms(i)%pos` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calibration_data_module.f90#L75), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_read_parms_cal.f90#L34)).

Intended upper limit constraining upward parameter adjustments during channel sediment soft calibration (struct default `0.`).

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
