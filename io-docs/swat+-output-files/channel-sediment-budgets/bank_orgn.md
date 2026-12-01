---
description: "Organic nitrogen mass added by SWAT-DEG channel bank erosion."
---

# bank_orgn

**Code reference:** `ch_sed_bud(ich)%bank_orgn` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L79); [calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L241-L248); [assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L394)).

Organic nitrogen contributed by bank erosion (`bank_ero%orgn`) and added to `ht1`:

$$
N_{\text{bank,org}} = \frac{M_{\text{bank}} \, C_{\text{N}}}{1000}
$$

where $N_{\text{bank,org}}$ (`kg`) is bank organic N (`bank_orgn`), $M_{\text{bank}}$ (`tons`) is `bank_ero%sed`, and $C_{\text{N}}$ (`mg/kg`) is `n_conc` from `hyd-sed-lte.cha`.

**Unit:** kg (`kg/yr` in `_aa`). Note that the printed units row (`sdch_bud_hdr_units`) erroneously labels this column as `tons` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L437)).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L746-L816)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
