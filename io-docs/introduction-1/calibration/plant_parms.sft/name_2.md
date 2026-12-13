---
description: Plant or crop name for a parameter row in plant_parms.sft.
---

# name

**Code reference:** `pl_prms(i)%prm(ilum)%name` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calibration_data_module.f90#L155), [match](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pl_read_parms_cal.f90#L94)).

Plant or crop identifier (up to 16 characters, struct default `"default"`). Matched against `pcom(iihru)%pl(ipl)` in [`pl_read_parms_cal.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pl_read_parms_cal.f90#L94) to initialize matching plants across the region's HRUs.
