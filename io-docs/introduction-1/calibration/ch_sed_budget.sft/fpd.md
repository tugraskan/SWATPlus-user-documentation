---
description: Target flood-plain accretion rate in ch_sed_budget.sft.
---

# fpd

**Code reference:** `chcal(i)%ord(iord)%meas%fpd` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calibration_data_module.f90#L294), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_read_orders_cal.f90#L122)).

Target annual flood-plain sediment accretion rate (`mm/yr`, struct default `0.`).

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
