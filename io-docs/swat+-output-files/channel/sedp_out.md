---
description: "Sediment phosphorus leaving the channel"
---

# sedp_out

**Code reference:** `ch_out_d(ichan)%sedp` ([field declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L37); [individual array](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L165); [basin array](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L169)).

Daily sediment-bound phosphorus (kg P) leaving the channel after routing, [`ch_watqual4`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_watqual4.f90#L139-L355) transformations (using `ht1%flo` to convert concentration back to mass, or zeroing `ht2` when `rchdep <= 0.`), and optional `bsn_cc%qual2e == 1` override from `ht1 +/- ch_trans` ([QUAL2E override](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L214-L229)). Allocation withdrawals in [`wallo_withdraw`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wallo_withdraw.f90#L73-L85) reduce `ht2%flo` without scaling `sedp_out`. Assigned to `ch_out_d` in [`sd_channel_control3`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L380-L381,433-434) (bypassed for `chl <= 1.e-3` km at [`command`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L379-L391)).

**Unit:** kg. Monthly and yearly reports sum daily masses across complete calendar months (omitting any final partial month); average-annual reports divide the multi-year total by `time%yrs_prt` in both `channel_sd_aa` ([individual writes](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_output.f90#L33-L115)) and `basin_sd_cha_aa` ([basin writes](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_sdchannel_output.f90#L44-L95)).

[Back to the SD channel general schema](sd-channel-general.md).
