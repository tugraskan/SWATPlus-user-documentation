---
description: Number of plants or land uses in a plant_parms.sft region.
---

# lum\_num

**Code reference:** `pl_prms(i)%lum_num` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calibration_data_module.f90#L166), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_read_parms_cal.f90#L48)).

Integer count (struct default `0`) of land uses or crops defined within the region. Multiplied by `parms` in [`pl_read_parms_cal.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_read_parms_cal.f90#L78-L89) and [`pl_write_parms_cal.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pl_write_parms_cal.f90#L33) to size the parameter array (`lum_num * parms`).
