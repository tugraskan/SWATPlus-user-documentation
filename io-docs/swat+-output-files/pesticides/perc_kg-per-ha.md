---
description: "Dissolved pesticide mass leaching below the bottom soil layer in HRU output (kg/ha)."
---

# perc_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%perc` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L14); [leaching assignment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_lch.f90#L87-L95)).

Dissolved pesticide mass percolating out of the bottom soil layer (`ly == soil(j)%nly`). In [`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_lch.f90#L87-L95), intermediate layers (`ly < nly`) move leached pesticide into `ly + 1` without incrementing `perc`, while the bottom layer assigns its percolation loss to `perc`:

$$
M_{\text{perc}} = \min\!\left(M_{n_{\text{ly}}},\;c_{o,n_{\text{ly}}}\,Q_{\text{prk},n_{\text{ly}}}\right)
$$

where $M_{\text{perc}}$ is bottom-layer percolation export (`perc_kg/ha`, `kg/ha`), $M_{n_{\text{ly}}}$ is available pesticide mass in the bottom soil layer (`kg/ha`), $c_{o,n_{\text{ly}}}$ is its solubility-capped dissolved concentration (`kg/(mm ha)`), and $Q_{\text{prk},n_{\text{ly}}}$ is percolation from the bottom layer (`mm`). Multiplied by HRU area, `perc` populates the recharge hydrograph `obcs(icmd)%hd(2)%pest` ([recharge hydrograph](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L108-L110)), which is routed separately from total surface/lateral/tile outflow `hd(1)%pest`.

**Unit:** `kg/ha`.

Monthly and yearly rows report period totals (omitting a trailing partial month in `_yr` and `_aa`), and average-annual rows divide by `time%yrs_prt` ([averaging operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L184)). In `basin_ls_pest_*`, values are unweighted HRU sums and `bpestb_y` is not reset at year-end ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
