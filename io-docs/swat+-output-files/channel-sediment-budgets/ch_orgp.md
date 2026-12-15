---
description: "Sediment-bound (organic) phosphorus mass deposited in the SWAT-DEG channel."
---

# ch_orgp

**Code reference:** `ch_sed_bud(ich)%ch_orgp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L89); [calculation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_sediment3.f90#L267-L271); [assignment](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_control3.f90#L413)).

In-channel sediment-associated (organic) phosphorus deposition (`ch_dep%sedp`) subtracted from `ht1`, computed as bank-eroded sediment-associated phosphorus times `wash_bed_fr` and `p_dep_enr`:

$$
P_{\text{ch,org}} = r_{\text{P,enr}} \, f_{\text{wb}} \, P_{\text{bank,org}}
$$

where $P_{\text{ch,org}}$ (`kg`) is channel organic P deposition (`ch_orgp`), $r_{\text{P,enr}}$ is `p_dep_enr`, $f_{\text{wb}}$ is `wash_bed_fr`, and $P_{\text{bank,org}}$ (`kg`) is `bank_ero%sedp`.

**Unit:** kg (`kg/yr` in `_aa`). Note that the printed units row (`sdch_bud_hdr_units`) erroneously labels this column as `tons` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L447)).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L748-L818)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
