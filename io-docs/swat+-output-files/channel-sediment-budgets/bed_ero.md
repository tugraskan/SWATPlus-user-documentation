---
description: "Calculated bed sediment erosion after applying wash_bed_fr."
---

# bed_ero

**Code reference:** `ch_sed_bud(ich)%bed_ero` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L69); [calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L275-L298); [assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L417)).

Calculated bed sediment erosion (`bed_ero%sed`) when channel slope exceeds `1.e-6` and velocity exceeds $0.293\sqrt{d_{50}}$:

$$
M_{\text{bed}} = f_{\text{wb}} \, E_{\text{btm,t}}
$$

where $M_{\text{bed}}$ (`tons`) is `bed_ero`, $f_{\text{wb}}$ is `wash_bed_fr`, and $E_{\text{btm,t}}$ (`tons`) is gross bed erosion mass (reported as `ebtm_t` in `ch_sedbud_*`). The budget records `bed_ero`, while the line that would add `bed_ero` to routed flow `ht1` is commented out ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L298)).

**Unit:** tons (`tons/yr` in `_aa`).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L746-L816)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
