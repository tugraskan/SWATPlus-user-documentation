---
description: Urban runoff simulation option
---

# urb\_ro

**Code reference:** `lum(ilu)%urb_ro` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/landuse_data_module.f90#L13), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/landuse_read.f90#L56)).

Character string (`len=40`, default `""`) selecting the urban runoff sediment and nutrient loading algorithm. Copied to `hru(iihru)%luse%urb_ro` in [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_init.f90#L382) and evaluated in [`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_urban.f90#L91-L140); any other string (such as `"null"`) skips urban runoff loading calculations.

| Option             | Description                                                    |
| ------------------ | -------------------------------------------------------------- |
| `usgs_reg`         | USGS linear regression equations (Driver and Tasker, 1988)     |
| `buildup_washoff`  | SWMM-style build-up/wash-off algorithm (Huber and Dickinson, 1988) |

#### References

> Driver and Tasker (1988)
>
> Huber and Dickinson (1988)
