---
description: "Seepage leaving the bottom of the aquifer"
---

# seep

**Code reference:** `aqu_d(iaq)%seep` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L42); [1-D calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L123-L127)).

Water leaving through the bottom of the aquifer as a fraction of daily recharge, capped at remaining storage after groundwater baseflow:

$$Q_{\text{seep}} = \min\!\left(S,\ R\,f_{\text{seep}}\right)$$

where $Q_{\text{seep}}$ (`mm`) is deep seepage (`aqu_d%seep`), $S$ (`mm`) is available aquifer storage (`aqu_d%stor`), $R$ (`mm`) is daily recharge (`aqu_d%rchrg`), and $f_{\text{seep}}$ (dimensionless) is the seepage fraction (`aqu_dat%seep`). The volume `10. * seep * area_ha` (`m3/d`) is assigned to outgoing recharge hydrograph `ob(icmd)%hd(2)%flo`, and `seep` is subtracted from `stor`.

**Unit:** mm.

Daily output gives the daily exchange; monthly and yearly outputs sum exchanges over the period; average-annual output divides accumulated yearly totals by `time%yrs_prt` ([accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L17-L68)). Basin output weights aquifer values by `aqu_prm(iaq)%area_ha / bsn%area_tot_ha` ([basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L19-L22)).

[Back to the output table](README.md).
