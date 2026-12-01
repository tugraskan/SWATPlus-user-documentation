---
description: "Nitrate nitrogen leaving with groundwater discharge"
---

# no3_lat

**Code reference:** `aqu_d(iaq)%no3_lat` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L50); [1-D calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L144-L156)).

Nitrate nitrogen transported out with groundwater baseflow (`flo`), expressed per unit aquifer area. When post-outflow storage satisfies $S > 10^{-6}\text{ mm}$, the controller computes nitrate concentration $C_{\text{no3}} = N_{\text{st}} / S$ (`kg/ha/mm`); otherwise $C_{\text{no3}} = 0$. When $|C_{\text{no3}}| \ge 10^{-15}$, groundwater nitrate loading is:

$$N_{\text{lat}} = \min\!\left(N_{\text{st}},\ C_{\text{no3}}\,Q_{\text{gw}}\right)$$

where $N_{\text{lat}}$ (`kg N/ha`) is daily lateral nitrate load (`aqu_d%no3_lat`), $N_{\text{st}}$ (`kg N/ha`) is stored nitrate (`aqu_d%no3_st`), $C_{\text{no3}}$ (`kg N/ha/mm`) is aquifer nitrate concentration, and $Q_{\text{gw}}$ (`mm`) is groundwater flow (`aqu_d%flo`). When $|C_{\text{no3}}| < 10^{-15}$, $N_{\text{lat}} = 0$. The total mass `no3_lat * area_ha` (`kg N`) is written to `ob(icmd)%hd(1)%no3` and `no3_lat` is subtracted from `no3_st`.

**Unit:** kg N/ha in the daily convention. The underlying `no3_st` field has initialization and allocation mass-basis caveats; see [no3_st](no3_st.md).

Daily output gives the daily exchange; monthly and yearly outputs sum daily exchanges over the period; average-annual output divides accumulated yearly totals by `time%yrs_prt` ([accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L17-L68)). Basin output weights by `aqu_prm(iaq)%area_ha / bsn%area_tot_ha` ([basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L19-L22)).

[Back to the output table](README.md).
