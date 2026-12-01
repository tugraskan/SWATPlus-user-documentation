---
description: "Daily pesticide mass intercepted by plant foliage during application in HRU and landscape output (kg/ha)."
---

# apply_f_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%apply_f` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L16); [application split](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_apply.f90#L36-L60)).

Daily sum of pesticide mass apportioned to plant foliage across all `pest_apply` events on the HRU. Using the fresh per-plant LAI sum (`lai_sum_local`), [`pest_apply.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_apply.f90#L42-L60) computes the ground-cover fraction and foliar application mass:

$$
f_{\text{gc}} = \max\!\left(0,\;\frac{1.99532 - \operatorname{erfc}(1.333\,\text{LAI}_{\text{sum}} - 2)}{2.1}\right)
$$

$$
A_f = f_{\text{gc}}\,M_{\text{app}}
$$

where $f_{\text{gc}}$ is the canopy ground-cover fraction (dimensionless), $\text{LAI}_{\text{sum}}$ is the summed plant LAI (`m2/m2`), $A_f$ is the foliar application added to `apply_f` (`kg/ha`), and $M_{\text{app}}$ is the applied pesticide rate (`pest_kg`, `kg/ha`). If `lai_sum_local <= 1.e-6` while $f_{\text{gc}} > 0$ (which occurs for $\text{LAI}_{\text{sum}} = 0$ because $\operatorname{erfc}(-2) \approx 1.9953227$, giving $f_{\text{gc}} \approx 0$ only up to rounding), foliar storage update is skipped while `apply_f` still records $f_{\text{gc}} M_{\text{app}}$ ([plant threshold](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_apply.f90#L46-L59)).

**Unit:** `kg/ha`.

Monthly and yearly rows report period totals of daily applications (excluding any final partial month in `_yr` and `_aa`), and average-annual rows divide the accumulated total by `time%yrs_prt` ([division operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L161); [averaging operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L186)). In `basin_ls_pest_*`, values are unweighted HRU sums and `bpestb_y` is not reset at year-end ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
