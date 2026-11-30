---
description: "Calculated soluble-phosphorus load in the 1-D controller"
---

# minp

**Code reference:** `aqu_d(iaq)%minp` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L45); [1-D assignments](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L173-L175), [duplicate assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L273-L275)).

Soluble-phosphorus load computed twice in [`aqu_1d_control`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L173-L175) from incoming hydrograph water volume and a fixed aquifer concentration, then copied to outgoing `ob(icmd)%hd(1)%solp`:

$$P_{\text{min}} = \frac{Q_{\text{in}}\,C_{\text{minp}}}{1000}$$

where $P_{\text{min}}$ (`kg P`) is the computed mineral-P load (`aqu_d%minp`), $Q_{\text{in}}$ (`m3`) is incoming hydrograph flow (`ob(icmd)%hin%flo`), and $C_{\text{minp}}$ (`mg/L` or `ppm`) is the fixed concentration (`aqu_dat%minp`). It uses incoming rather than outgoing water volume and overwrites the value computed in [`aqu_initial`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_initial.f90#L177); this is not a stored-phosphorus mass balance.

**Unit:** kg P in this 1-D calculation. Volume in `m3` times concentration in `mg/L` divided by `1000` yields `kg` without division by aquifer area, contradicting both the `kg/ha_P` printed header unit ([units definition](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_module.f90#L149)) and the storage comment.

Monthly and yearly outputs sum daily values (treating `minp` as an exchange rather than a state); average-annual output divides accumulated yearly totals by `time%yrs_prt` ([accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aquifer_output.f90#L17-L68)). Basin output weights these whole-aquifer `kg` loads by `aqu_prm(iaq)%area_ha / bsn%area_tot_ha` ([basin aggregation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aquifer_output.f90#L19-L22)), producing neither a basin total nor an area-normalized `kg/ha` rate.

Water allocation also accesses `aqu_d%minp`: [`wallo_canal`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_canal.f90#L45) adds soluble-P mass, while [`wallo_withdraw`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_withdraw.f90#L120-L123) reduces `minp` by `(1 - rto)` and multiplies by `area_ha` to build `outflo_om%solp` before `aqu_1d_control` overwrites `aqu_d%minp` later in the same step.

[Back to the output table](README.md).
