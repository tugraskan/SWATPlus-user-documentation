---
description: "Outgoing nitrate nitrogen mass leaving the SWAT-DEG channel."
---

# out_no3

**Code reference:** `ch_sed_bud(ich)%out_no3` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L72); [assignment](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L396)).

Nitrate nitrogen mass leaving the SWAT-DEG channel (`ht2%no3`) after routing, water-quality transformations (`ch_watqual4` or the `qual2e == 1` overwrite from `ht1%no3 - ch_trans%no3`), and point-of-diversion allocation. Near-zero-length bypassed channels (`chl <= 1.e-3` km) report `0`.

**Unit:** kg (`kg/yr` in `_aa`). Note that the printed units row (`sdch_bud_hdr_units`) erroneously labels this column as `tons` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L430)).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L748-L818)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
