---
description: "Floodplain nitrate nitrogen deposition, set to zero in source."
---

# fp_no3

**Code reference:** `ch_sed_bud(ich)%fp_no3` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L74); [calculation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_sediment3.f90#L158); [assignment](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L398)).

Floodplain nitrate nitrogen deposition (`fp_dep%no3`). In SWAT+ dev (`5d5a7a53`), `sd_channel_sediment3` explicitly sets `fp_dep%no3 = 0.`, so this column always prints `0`.

**Unit:** kg (`kg/yr` in `_aa`). Note that the printed units row (`sdch_bud_hdr_units`) erroneously labels this column as `tons` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L432)).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt`.

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
