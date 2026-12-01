---
description: "Sediment mass eroded from SWAT-DEG channel banks."
---

# bank_ero

**Code reference:** `ch_sed_bud(ich)%bank_ero` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L68); [calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L212-L248); [assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L379)).

Sediment mass eroded from channel banks (`bank_ero%sed`) and added to `ht1` when channel inflow exceeds `1.e-6` m³. The daily routine fixes `cov = 1.0` and `w_yr = 0.02`:

$$
E_{\text{bank,t}} = E_{\text{bank,m}} \cdot D \cdot \rho_b \cdot L \cdot 1000
$$

where $E_{\text{bank,t}}$ (`tons`) is bank erosion mass (`bank_ero`), $E_{\text{bank,m}}$ (`m`) is daily lateral bank cut, $D$ (`m`) is channel depth `chd`, $\rho_b$ (`t/m3`) is bulk density `ch_bd`, and $L$ (`km`) is channel length `chl` (see [bank erosion equations](channel-erosion-by-channel.md#erosion-and-deposition-calculations)).

**Unit:** tons (`tons/yr` in `_aa`).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L746-L816)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
