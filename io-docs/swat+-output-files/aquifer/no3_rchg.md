---
description: "Nitrate nitrogen entering with recharge"
---

# no3_rchg

**Code reference:** `aqu_d(iaq)%no3_rchg` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L48); [1-D calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L139-L141)).

Nitrate nitrogen entering the aquifer with incoming hydrograph recharge, expressed per unit aquifer area:

$$N_{\text{rchg}} = \frac{M_{\text{no3,in}}}{A_{\text{aqu}}}$$

where $N_{\text{rchg}}$ (`kg N/ha`) is daily nitrate recharge (`aqu_d%no3_rchg`), $M_{\text{no3,in}}$ (`kg N`) is incoming hydrograph nitrate mass (`ob(icmd)%hin%no3`), and $A_{\text{aqu}}$ (`ha`) is aquifer object area (`ob(icmd)%area_ha`).

**Unit:** kg N/ha.

Daily output gives the daily exchange; monthly and yearly outputs sum daily exchanges over the period; average-annual output divides accumulated yearly totals by `time%yrs_prt` ([accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L17-L68)). Basin output weights aquifer values by `aqu_prm(iaq)%area_ha / bsn%area_tot_ha` ([basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L19-L22)).

[Back to the output table](README.md).
