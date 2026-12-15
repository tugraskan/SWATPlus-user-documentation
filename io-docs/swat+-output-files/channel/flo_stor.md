---
description: "Flow storage in the channel"
---

# flo_stor

**Code reference:** `ch_stor(ichan)%flo` ([field declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L34); [array declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L107); [basin storage](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L157)).

Current in-channel water volume after [`ch_rtmusk`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_rtmusk.f90#L175-L186) separates overbank floodplain storage (`fp_stor`, excluded here) and subtracts transmission loss and evaporation ([channel losses](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_rtmusk.f90#L192-L227)). Initialized in [`sd_hydsed_init`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_hydsed_init.f90#L209-L252). When GWFlow is active (`bsn_cc%gwflow == 1`), SWAT+ dev (`5d5a7a53`) adds GWFlow channel exchange, tile drainage, saturation excess, and canal seepage to the day's inflow (`ht1`) rather than to `ch_stor%flo`, so they reach storage through routing ([`gwflow_channel_exch`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_channel_exch.f90#L96-L109)).

**Unit:** m3. Because accumulation into `ch_stor_m`, `ch_stor_y`, and `ch_stor_a` is commented out ([commented accumulators](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_output.f90#L18)), **all four intervals (`_day`, `_mon`, `_yr`, `_aa`) print the instantaneous `ch_stor` value on the reporting date** ([individual writes](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_output.f90#L33-L115); [basin writes](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_sdchannel_output.f90#L21,34,53,74,92)).

[Back to the SD channel general schema](sd-channel-general.md).
