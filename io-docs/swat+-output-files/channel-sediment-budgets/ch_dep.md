---
description: "Sediment mass deposited in the SWAT-DEG channel."
---

# ch_dep

**Code reference:** `ch_sed_bud(ich)%ch_dep` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L67); [calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L267-L271); [assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L378)).

In-channel sediment deposition (`ch_dep%sed`) subtracted from `ht1` when channel inflow exceeds `1.e-6` m³. The fall-velocity equation is commented out, so `ch_dep` is computed as the `wash_bed_fr` fraction of eroded bank sediment:

$$
M_{\text{ch,dep}} = f_{\text{wb}} \, M_{\text{bank}}
$$

where $M_{\text{ch,dep}}$ (`tons`) is channel sediment deposition (`ch_dep`), $f_{\text{wb}}$ is `wash_bed_fr` from `sed_nut.cha`, and $M_{\text{bank}}$ (`tons`) is eroded bank sediment (`bank_ero%sed`).

**Unit:** tons (`tons/yr` in `_aa`).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L746-L816)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
