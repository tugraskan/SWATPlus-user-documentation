---
description: "Outgoing soluble phosphorus mass leaving the SWAT-DEG channel."
---

# out_solp

**Code reference:** `ch_sed_bud(ich)%out_solp` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_module.f90#L83); [assignment](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_control3.f90#L407)).

Soluble phosphorus mass leaving the SWAT-DEG channel (`ht2%solp`) after bank erosion, routing, water-quality transformations (`ch_watqual4` or the `qual2e == 1` overwrite from `ht1%solp - ch_trans%solp`), and point-of-diversion allocation. Near-zero-length bypassed channels (`chl <= 1.e-3` km) report `0`.

**Unit:** kg (`kg/yr` in `_aa`). Note that the printed units row (`sdch_bud_hdr_units`) erroneously labels this column as `tons` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_module.f90#L441)).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_module.f90#L746-L816)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
