---
description: "Coefficient influencing the magnitude of groundwater temperature contributions to the channel"
---

# gw

**Code reference:** `w_temp(ich_temp)%gw` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L172)).

Dimensionless coefficient (struct default `1.0`) intended to scale the groundwater temperature contribution in [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_temp.f90#L332). Because [`ch_read_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_temp.f90#L50-L55) loads rows into `w_temp(1:)` while [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_temp.f90#L201) reads `w_temp(0)%gw`, source reading indicates entered values do not affect simulation results at `5d5a7a53`.
