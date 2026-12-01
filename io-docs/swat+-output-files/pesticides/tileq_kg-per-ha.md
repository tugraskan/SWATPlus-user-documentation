---
description: "Dissolved pesticide mass removed from the drain layer by tile drainage in HRU output (kg/ha)."
---

# tileq_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%tileq` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L13); [drain layer assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_lch.f90#L69-L75)).

Dissolved pesticide removed from the drain layer (`ly == hru(j)%lumv%ldrain`) by positive tile flow (`qtile > 0.`) in [`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_lch.f90#L69-L75):

$$
M_{\text{tile}} = \min\!\left(M_{l_{\text{drain}}},\;c_{o,l_{\text{drain}}}\,Q_{\text{tile}}\right)
$$

where $M_{\text{tile}}$ is the tile export (`tileq_kg/ha`, `kg/ha`), $M_{l_{\text{drain}}}$ is available pesticide mass in the drain layer (`kg/ha`), $c_{o,l_{\text{drain}}}$ is its solubility-capped dissolved concentration (`kg/(mm ha)`), and $Q_{\text{tile}}$ is tile flow depth (`mm`). Note that `pest_lch` does not explicitly reset `tileq = 0.` before the layer loop, relying on the HRU daily reset (`hru_control`). The tile hydrograph reports this amount times HRU area ([tile hydrograph](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L141-L145)), before any HRU saturated-buffer diversion ([saturated-buffer diversion](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L642-L653)).

**Unit:** `kg/ha`.

Monthly and yearly rows report period totals (omitting a trailing partial month in `_yr` and `_aa`), and average-annual rows divide by `time%yrs_prt` ([averaging operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L183)). In `basin_ls_pest_*`, values are unweighted HRU sums and `bpestb_y` is not reset at year-end ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
