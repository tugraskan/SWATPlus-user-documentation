---
description: "Daily pesticide mass applied to soil layers 1 and 2 in HRU and landscape output (kg/ha)."
---

# apply_s_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%apply_s` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L15); [soil application](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_apply.f90#L42-L60)).

Daily sum of pesticide mass reaching the soil across all `pest_apply` events on the HRU. [`pest_apply.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_apply.f90#L52-L60) partitions the non-foliar fraction $(1 - f_{\text{gc}})$ between soil layer 1 (fraction `surf_frac`) and layer 2 (fraction $1 - f_{\text{surf}}$) and accumulates the total into `apply_s`:

$$
A_s = (1 - f_{\text{gc}})\,M_{\text{app}}
$$

where $A_s$ is the soil application added to `apply_s` (`kg/ha`), $f_{\text{gc}}$ is the canopy ground-cover fraction (dimensionless), and $M_{\text{app}}$ is the applied pesticide rate (`pest_kg`, `kg/ha`).

**Unit:** `kg/ha`.

Monthly and yearly rows report period totals (excluding any trailing partial month in `_yr` and `_aa`), and average-annual rows divide the accumulated total by `time%yrs_prt` ([division operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L160); [averaging operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L185)). In `basin_ls_pest_*`, values are unweighted HRU sums and `bpestb_y` is not reset at year-end ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
