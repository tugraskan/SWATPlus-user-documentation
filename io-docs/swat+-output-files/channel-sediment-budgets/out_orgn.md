---
description: "Outgoing organic nitrogen mass leaving the SWAT-DEG channel."
---

# out_orgn

**Code reference:** `ch_sed_bud(ich)%out_orgn` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L73); [assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L388)).

Organic nitrogen mass leaving the SWAT-DEG channel (`ht2%orgn`) after deposition, bank erosion, routing, water-quality transformations (`ch_watqual4` or the `qual2e == 1` overwrite from `ht1%orgn + ch_trans%orgn`), and point-of-diversion allocation. Near-zero-length bypassed channels (`chl <= 1.e-3` km) report `0`.

**Unit:** kg (`kg/yr` in `_aa`). Note that the printed units row (`sdch_bud_hdr_units`) erroneously labels this column as `tons` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L431)).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L746-L816)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
