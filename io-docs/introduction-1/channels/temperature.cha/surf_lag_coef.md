---
description: "Coefficient applied to the surface runoff air temperature lag; also applied to snow temperature lag"
---

# surf_lag_coef

**Code reference:** `w_temp(ich_temp)%surf_lag_coef` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L179)).

Dimensionless coefficient (struct default `0.75`) intended to scale lagged surface-runoff and snowmelt air temperature in [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_temp.f90#L331-L334). Because [`ch_read_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_temp.f90#L50-L55) loads rows into `w_temp(1:)` while [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_temp.f90#L197) reads `w_temp(0)%surf_lag_coef`, source reading indicates entered values do not affect simulation results at `5d5a7a53`.
