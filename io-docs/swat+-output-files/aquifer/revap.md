---
description: "Groundwater used for evaporation and plant uptake"
---

# revap

**Code reference:** `aqu_d(iaq)%revap` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L43); [1-D calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L130-L136)).

Groundwater moving upward into the overlying unsaturated zone for evaporation and deep-root uptake. When $d_{\text{wt}} < d_{\text{revapmin}}$ (strict inequality), revap is computed from weather-station potential evapotranspiration and capped at remaining storage:

$$E_{\text{revap}} = \min\!\left(S,\ E_{\text{pot}}\,c_{\text{revap}}\right)$$

where $E_{\text{revap}}$ (`mm`) is daily revap (`aqu_d%revap`), $S$ (`mm`) is available aquifer storage (`aqu_d%stor`), $E_{\text{pot}}$ (`mm`) is station potential ET (`wst(iwst)%weat%pet`), and $c_{\text{revap}}$ (dimensionless) is the revap coefficient (`aqu_dat%revap_co`). When $d_{\text{wt}} \ge d_{\text{revapmin}}$, $E_{\text{revap}} = 0$.

**Unit:** mm.

Daily output gives the daily exchange; monthly and yearly outputs sum exchanges over the period; average-annual output divides accumulated yearly totals by `time%yrs_prt` ([accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L17-L68)). Basin output weights aquifer values by `aqu_prm(iaq)%area_ha / bsn%area_tot_ha` ([basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L19-L22)).

[Back to the output table](README.md).
