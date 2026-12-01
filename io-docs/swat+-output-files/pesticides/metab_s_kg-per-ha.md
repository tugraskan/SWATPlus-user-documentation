---
description: "Daughter pesticide mass formed in soil from parent decay in HRU output (kg/ha)."
---

# metab_s_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%metab_s` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L20); [soil transformation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_decay.f90#L59-L66)).

Daily mass formed in soil from the decay of parent pesticides, reported on the daughter pesticide's row and summed across all soil layers in [`pest_decay.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_decay.f90#L59-L66):

$$
M_{\text{metab},s} = \Delta M_{s,p} \cdot f_{\text{soil}} \cdot \frac{\text{MW}_d}{\text{MW}_p}
$$

where $M_{\text{metab},s}$ is the daughter mass formed (`metab_s_kg/ha`, `kg/ha`), $\Delta M_{s,p}$ is the parent pesticide soil decay mass (`kg/ha`), $f_{\text{soil}}$ is the configured soil formation fraction (`soil_fr`), and $\text{MW}_{d} / \text{MW}_{p}$ is the daughter-to-parent molecular-weight ratio (`mol_wt`).

**Unit:** `kg/ha`.

Monthly and yearly rows report period totals (omitting a trailing partial month in `_yr` and `_aa`), and average-annual rows divide the accumulated total by `time%yrs_prt` ([division operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L165); [averaging operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L190)). In `basin_ls_pest_*`, values are unweighted HRU sums and `bpestb_y` is not reset at year-end ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
