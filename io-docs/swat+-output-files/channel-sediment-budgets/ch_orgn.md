---
description: "Organic nitrogen mass deposited in the SWAT-DEG channel."
---

# ch_orgn

**Code reference:** `ch_sed_bud(ich)%ch_orgn` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L78); [calculation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_sediment3.f90#L267-L271); [assignment](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L402)).

In-channel organic nitrogen deposition (`ch_dep%orgn`) subtracted from `ht1`, computed as bank-eroded organic nitrogen times `wash_bed_fr` and `n_dep_enr`:

$$
N_{\text{ch,org}} = r_{\text{N,enr}} \, f_{\text{wb}} \, N_{\text{bank,org}}
$$

where $N_{\text{ch,org}}$ (`kg`) is channel organic N deposition (`ch_orgn`), $r_{\text{N,enr}}$ is `n_dep_enr`, $f_{\text{wb}}$ is `wash_bed_fr`, and $N_{\text{bank,org}}$ (`kg`) is `bank_ero%orgn`.

**Unit:** kg (`kg/yr` in `_aa`). Note that the printed units row (`sdch_bud_hdr_units`) erroneously labels this column as `tons` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L436)).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L748-L818)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
