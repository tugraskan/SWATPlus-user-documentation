---
description: "Sediment mass deposited on the floodplain during overbank flow."
---

# fp_dep

**Code reference:** `ch_sed_bud(ich)%fp_dep` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L66); [calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_sediment3.f90#L131-L162); [assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_control3.f90#L377)).

Sediment deposited on the floodplain (`fp_dep%sed`) and subtracted from `ht1` when channel inflow exceeds `1.e-6` m³ and the overbank flow fraction $f_{\text{ob}}$ exceeds `0.05`:

$$
M_{\text{fp,dep}} = \left(1 - \exp\!\left(-\frac{A_{\text{fp}}}{V_{\text{ob}}}\right)\right) f_{\text{ob}} \, S_{\text{in}}
$$

where $M_{\text{fp,dep}}$ (`tons`) is floodplain sediment deposition (`fp_dep`), $A_{\text{fp}} = 5 \times \text{chw} \times \text{chl} \times 1000$ (`m2`) is floodplain area, $V_{\text{ob}} = f_{\text{ob}} \, V_{\text{in}}$ (`m3`) is overbank volume, $f_{\text{ob}} = \min(1, \max(0, 0.8 \, Q_p^3 / (Q_p^3 + Q_{\text{bf}}^3)))$ is the overbank flow fraction, and $S_{\text{in}}$ (`tons`) is inflow sediment mass.

**Unit:** tons (`tons/yr` in `_aa`).

Monthly and yearly rows sum daily values (omitting any final partial month); average-annual rows divide the accumulated yearly total by `time%yrs_prt` ([`sd_channel_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sd_channel_module.f90#L746-L816)).

[Back to the channel nutrient and sediment budget schema](channel-nutrient-sediment-budget.md).
