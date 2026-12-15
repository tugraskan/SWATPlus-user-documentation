---
description: "Incoming soluble phosphorus mass entering the SWAT-DEG channel."
---

# in_solp

**Code reference:** `ch_sed_bud(ich)%in_solp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L81); [assignment](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L405)).

Soluble phosphorus mass entering the SWAT-DEG channel (`ch_in_d(ich)%solp`), captured from `ht1` after water-allocation transfers, aquifer-link inflow, and `gwflow` exchanges and before channel sediment and nutrient routing ([inflow snapshot](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L165)). Near-zero-length bypassed channels (`chl <= 1.e-3` km) report `0`.

**Unit:** kg (`kg/yr` in `_aa`). Note that the printed units row (`sdch_bud_hdr_units`) erroneously labels this column as `tons` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L439)).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L748-L818)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
