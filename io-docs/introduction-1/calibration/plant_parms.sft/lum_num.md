---
description: Number of plants or land uses in a plant_parms.sft region.
---

# lum\_num

**Code reference:** `pl_prms(i)%lum_num` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calibration_data_module.f90#L166), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pl_read_parms_cal.f90#L48)).

Integer count (struct default `0`) of land uses or crops defined within the region. Multiplied by `parms` in [`pl_read_parms_cal.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pl_read_parms_cal.f90#L78-L89) and [`pl_write_parms_cal.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pl_write_parms_cal.f90#L33) to size the parameter array (`lum_num * parms`).
