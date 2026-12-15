---
description: "Channel bed deposition"
---

# ch_dep

**Code reference:** `ch_d(jrch)%ch_dep` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_module.f90#L179)).

Sediment mass deposited on the channel bed. In SWAT+ dev (`5d5a7a53`), the `case ("chan")` routing branch in [`command`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L307-L312) is commented out, while [`channel_output`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_output.f90#L1-L72) and [`basin_channel_output`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_channel_output.f90#L1-L69) still execute after `time%yrs > pco%nyskip` ([individual caller](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L577-L579); [basin caller](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L641)), so this column prints `0.000` when `sp_ob%chan > 0`. Furthermore, [`ch_add`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_module.f90#L415-L416), [`ch_div`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_module.f90#L479-L480), and [`ch_mult`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_module.f90#L517-L518) omit `ch_dep`, so aggregated rows would stay `0.` even if populated.

**Unit:** tons (units row prints `----`, [units declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_module.f90#L317-L338)). Both [`channel_output`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_output.f90#L37-L68) and [`basin_channel_output`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_channel_output.f90#L33-L64) sum daily `ch_d` values across complete calendar months (without dividing by day counts in `_mon` or `_yr`), omit any final partial month from `_yr` and `_aa`, and divide `_aa` by `time%yrs_prt`.

[Back to the alternate channel routing schema](alternate-channel-routing.md).
