---
description: "Sediment-bound (organic) phosphorus mass added by SWAT-DEG channel bank erosion."
---

# bank_orgp

**Code reference:** `ch_sed_bud(ich)%bank_orgp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L90); [calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L242-L248); [assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L405)).

Sediment-associated (organic) phosphorus contributed by bank erosion (`bank_ero%sedp`) and added to `ht1`:

$$
P_{\text{bank,org}} = (1 - f_{\text{bio}}) \, \frac{M_{\text{bank}} \, C_{\text{P}}}{1000}
$$

where $P_{\text{bank,org}}$ (`kg`) is bank organic P (`bank_orgp`), $f_{\text{bio}}$ is `p_bio` from `hyd-sed-lte.cha`, $M_{\text{bank}}$ (`tons`) is `bank_ero%sed`, and $C_{\text{P}}$ (`mg/kg`) is `p_conc`.

**Unit:** kg (`kg/yr` in `_aa`). Note that the printed units row (`sdch_bud_hdr_units`) erroneously labels this column as `tons` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L448)).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L746-L816)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
