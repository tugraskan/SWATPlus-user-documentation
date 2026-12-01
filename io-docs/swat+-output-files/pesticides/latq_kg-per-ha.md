---
description: "Dissolved pesticide mass exported in subsurface lateral flow across soil layers in HRU output (kg/ha)."
---

# latq_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%latq` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L12); [lateral transport](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_lch.f90#L77-L85)).

Dissolved pesticide mass removed from all soil layers by lateral subsurface flow (`soil(j)%ly(ly)%flat`) when layer pesticide mass `>= 0.0001` kg/ha and total layer flow `vf > 0.`. In [`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_lch.f90#L78-L85), layer 1 uses the percolation-scaled concentration $\beta_{\text{perc}}\,c_{o,1}$ (`csurf`) while deeper layers use $c_{o,l}$ directly:

$$
M_{\text{latq}} = \min\!\left(M_1,\;\beta_{\text{perc}}\,c_{o,1}\,Q_{\text{flat},1}\right) + \sum_{l=2}^{n_{\text{ly}}} \min\!\left(M_l,\;c_{o,l}\,Q_{\text{flat},l}\right)
$$

where $M_{\text{latq}}$ is the summed lateral export (`latq_kg/ha`, `kg/ha`), $M_l$ is remaining pesticide mass in layer $l$ (`kg/ha`), $c_{o,l}$ is the solubility-capped dissolved concentration (`kg/(mm ha)`), $\beta_{\text{perc}}$ is `bsn_prm%percop`, and $Q_{\text{flat},l}$ is lateral flow from layer $l$ (`mm`). This field times HRU area populates the lateral hydrograph `obcs(icmd)%hd(4)%pest` and total outflow `hd(1)%pest` ([lateral hydrograph](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L126-L128); [total hydrograph](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L172-L174)).

**Unit:** `kg/ha`.

Monthly and yearly rows report period totals (omitting a trailing partial month in `_yr` and `_aa`), and average-annual rows divide by `time%yrs_prt` ([averaging operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L182)). In `basin_ls_pest_*`, values are unweighted HRU sums and `bpestb_y` is not reset at year-end ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
