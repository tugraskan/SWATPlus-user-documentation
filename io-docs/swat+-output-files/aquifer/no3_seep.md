---
description: "Nitrate nitrogen leaving with seepage"
---

# no3_seep

**Code reference:** `aqu_d(iaq)%no3_seep` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L51); [1-D calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L167-L171)).

Nitrate nitrogen leaving the bottom of the aquifer with deep seepage (`seep`), expressed per unit aquifer area. Using the same $C_{\text{no3}}$ computed prior to `no3_lat` and `no3_loss` ([concentration step](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L144-L149)), when $|C_{\text{no3}}| \ge 10^{-15}$:

$$N_{\text{seep}} = \min\!\left(N_{\text{st,rem}},\ C_{\text{no3}}\,Q_{\text{seep}}\right)$$

where $N_{\text{seep}}$ (`kg N/ha`) is seepage nitrate (`aqu_d%no3_seep`), $N_{\text{st,rem}}$ (`kg N/ha`) is stored nitrate remaining after `no3_lat` and `no3_loss` (`aqu_d%no3_st`), $C_{\text{no3}}$ (`kg N/ha/mm`) is pre-loss aquifer nitrate concentration, and $Q_{\text{seep}}$ (`mm`) is deep seepage (`aqu_d%seep`). When $|C_{\text{no3}}| < 10^{-15}$, $N_{\text{seep}} = 0$. The total mass `no3_seep * area_ha` (`kg N`) is written to outgoing recharge hydrograph `ob(icmd)%hd(2)%no3`, and `no3_seep` is subtracted from `no3_st`.

**Unit:** kg N/ha in the daily convention. The underlying `no3_st` field has initialization and allocation mass-basis caveats; see [no3_st](no3_st.md).

Daily output gives the daily exchange; monthly and yearly outputs sum daily exchanges over the period; average-annual output divides accumulated yearly totals by `time%yrs_prt` ([accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L17-L68)). Basin output weights by `aqu_prm(iaq)%area_ha / bsn%area_tot_ha` ([basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L19-L22)).

[Back to the output table](README.md).
