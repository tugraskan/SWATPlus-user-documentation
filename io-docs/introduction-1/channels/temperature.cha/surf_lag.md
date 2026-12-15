---
description: "Average air temperature lag, in days, applied to surface runoff temperature inputs"
---

# surf_lag

**Code reference:** `w_temp(ich_temp)%surf_lag` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L176)).

Average air temperature lag in days (`2–5`, struct default `5`) intended for surface runoff temperature calculation in [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_temp.f90#L257-L272). Because [`ch_read_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_temp.f90#L50-L55) loads rows into `w_temp(1:)` while [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_temp.f90#L195) reads `w_temp(0)%surf_lag`, source reading indicates entered values do not affect simulation results at `5d5a7a53`.
