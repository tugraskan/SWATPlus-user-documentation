---
description: "Lag time applied to treated outflow"
---

# lag_days

**Code reference:** `wtp(iwtp)%lag_days` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_allocation_module.f90#L157), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/water_treatment_read.f90#L46)).

Treatment lag time before outflow (`days`; uninitialized in the derived-type definition). In `9ad57fee`, [`wallo_treatment.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_treatment.f90#L66,L87-L88) explicitly applies no lagging and resets `wtp_om_stor(iwtp) = hz` each day.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
