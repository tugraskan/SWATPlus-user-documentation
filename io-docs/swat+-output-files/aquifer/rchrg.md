---
description: "Recharge entering the aquifer"
---

# rchrg

**Code reference:** `aqu_d(iaq)%rchrg` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L41); [1-D calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L77-L98)).

Water entering the aquifer as recharge from incoming hydrographs, converted from volume to equivalent depth over aquifer area:

$$R = \frac{Q_{\text{in}}}{10\,A_{\text{aqu}}}$$

where $R$ (`mm`) is daily recharge (`aqu_d%rchrg`), $Q_{\text{in}}$ (`m3`) is incoming hydrograph flow (`ob(icmd)%hin%flo`), and $A_{\text{aqu}}$ (`ha`) is aquifer object area (`ob(icmd)%area_ha`). The recharge delay equation is commented out in [`aqu_1d_control`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L92-L98), so incoming flow enters aquifer storage on the same day. Direct seepage added to `stor` by [`wallo_canal`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_canal.f90#L43) is not included in `rchrg`.

**Unit:** mm.

Daily output gives the daily exchange; monthly and yearly outputs sum exchanges over the period; average-annual output divides accumulated yearly totals by `time%yrs_prt` ([accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L17-L68)). Basin output weights aquifer values by `aqu_prm(iaq)%area_ha / bsn%area_tot_ha` ([basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L19-L22)).

[Back to the output table](README.md).
