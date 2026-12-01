---
description: "Groundwater flow leaving the aquifer"
---

# flo

**Code reference:** `aqu_d(iaq)%flo` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L38); [1-D calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L110-L120)).

Water leaving the aquifer as groundwater baseflow, expressed as an equivalent depth over aquifer area (not a discharge rate in `m3/s`). When the water-table depth satisfies $d_{\text{wt}} \le d_{\text{flomin}}$, daily baseflow updates by exponential recession and is capped at available storage:

$$Q_{\text{gw},t} = \min\!\left(S_t,\ \max\!\left(0,\ Q_{\text{gw},t-1} e^{-\alpha} + R_t \left(1 - e^{-\alpha}\right)\right)\right)$$

where $Q_{\text{gw},t}$ and $Q_{\text{gw},t-1}$ (`mm`) are current and previous-day groundwater flow (`aqu_d%flo`), $S_t$ (`mm`) is aquifer storage (`aqu_d%stor`), $\alpha$ (`1/days`) is the baseflow recession factor (`aqu_dat%alpha`, stored as `aqu_prm%alpha_e`), and $R_t$ (`mm`) is daily recharge (`aqu_d%rchrg`). When $d_{\text{wt}} > d_{\text{flomin}}$, $Q_{\text{gw},t} = 0$. Outgoing hydrograph flow is converted to volume via `ob(icmd)%hd(1)%flo = 10. * flo * area_ha` (`m3/d`).

**Unit:** mm.

Daily output reports the daily exchange; monthly and yearly outputs sum daily exchanges over the period; average-annual output divides accumulated yearly totals by `time%yrs_prt` ([accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L17-L68)). Basin output weights each aquifer by `aqu_prm(iaq)%area_ha / bsn%area_tot_ha` ([basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L19-L22)).

[Back to the output table](README.md).
