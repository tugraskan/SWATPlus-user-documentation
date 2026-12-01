---
description: "Calculated bed soluble phosphorus without the kg unit divisor."
---

# bed_solp

**Code reference:** `ch_sed_bud(ich)%bed_solp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L87); [calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L294-L298); [assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L402)).

Calculated bed-erosion soluble phosphorus (`bed_ero%solp`). Unlike the bank calculation, the bed routine omits the `/ 1000.` divisor, so the output value is numerically 1,000 times the kg equivalent (`g`). The line that would add `bed_ero` to routed flow `ht1` is commented out ([`sd_channel_sediment3.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L294-L298)):

$$
P_{\text{bed,sol}} = f_{\text{bio}} \, M_{\text{bed}} \, C_{\text{P}}
$$

where $P_{\text{bed,sol}}$ (`t × mg/kg`) is `bed_solp`, $f_{\text{bio}}$ is `p_bio` from `hyd-sed-lte.cha`, $M_{\text{bed}}$ (`tons`) is `bed_ero%sed`, and $C_{\text{P}}$ (`mg/kg`) is `p_conc`.

**Unit:** `t × mg/kg` as written (divide by `1,000` for `kg`; printed units row `sdch_bud_hdr_units` erroneously labels it `tons`, [`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L445)).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt`.

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
