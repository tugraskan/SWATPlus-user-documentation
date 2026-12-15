---
description: "Sediment concentration"
---

# sed_conc

**Code reference:** `ch_d(jrch)%sed_conc` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_module.f90#L129)).

Suspended sediment concentration in channel outflow. In SWAT+ dev (`5d5a7a53`), the `case ("chan")` routing branch in [`command`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L307-L312) is commented out, while [`channel_output`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_output.f90#L1-L72) and [`basin_channel_output`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_channel_output.f90#L1-L69) still execute after `time%yrs > pco%nyskip` ([individual caller](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L577-L579); [basin caller](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L641)), so this column prints `0.000` when `sp_ob%chan > 0`. Note that [`ch_add`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_module.f90#L356-L418) sums concentrations rather than flow-weighting, and [`ch_div`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_module.f90#L420-L482) divides `_aa` by `time%yrs_prt`.

**Unit:** mg/L. Both [`channel_output`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_output.f90#L37-L68) and [`basin_channel_output`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_channel_output.f90#L33-L64) sum daily `ch_d` values across complete calendar months (without dividing by day counts in `_mon` or `_yr`), omit any final partial month from `_yr` and `_aa`, and divide `_aa` by `time%yrs_prt`.

[Back to the alternate channel routing schema](alternate-channel-routing.md).
