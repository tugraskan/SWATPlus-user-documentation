---
description: Electrical conductivity of the soil layer
---

# ec

**Code reference:** `soildb(isol)%ly(j)%ec` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soil_data_module.f90#L58)).

Electrical conductivity of the soil layer (`dS/m`; Fortran struct default: `0.0`), representing bulk soil salinity and ionic strength. The value is read in [`soil_db_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soil_db_read.f90#L71), copied to `soil%ly%ec` ([`soils_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soils_init.f90#L92)), modifiable during calibration ([`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cal_parm_select.f90#L338)), and echoed to soil-property snapshot outputs ([`soil_nutcarb_write.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soil_nutcarb_write.f90#L697)), but never enters simulation physics.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
