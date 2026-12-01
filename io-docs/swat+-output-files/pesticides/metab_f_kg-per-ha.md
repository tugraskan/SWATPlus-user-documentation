---
description: "Daughter pesticide mass formed on plant foliage from parent decay in HRU output (kg/ha)."
---

# metab_f_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%metab_f` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L21); [foliar transformation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_decay.f90#L87-L97)).

Daily mass formed on foliage from the decay of parent pesticides, reported on the daughter pesticide's row and summed across all plants on the HRU in [`pest_decay.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_decay.f90#L87-L97):

$$
M_{\text{metab},f} = \Delta M_{f,p} \cdot f_{\text{fol}} \cdot \frac{\text{MW}_d}{\text{MW}_p}
$$

where $M_{\text{metab},f}$ is the daughter mass formed (`metab_f_kg/ha`, `kg/ha`), $\Delta M_{f,p}$ is the parent pesticide foliar decay mass (`kg/ha`), $f_{\text{fol}}$ is the configured foliar formation fraction (`foliar_fr`), and $\text{MW}_{d} / \text{MW}_{p}$ is the daughter-to-parent molecular-weight ratio (`mol_wt`).

**Unit:** `kg/ha`.

Monthly and yearly rows report period totals (omitting a trailing partial month in `_yr` and `_aa`), and average-annual rows divide the accumulated total by `time%yrs_prt` ([division operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L166); [averaging operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L191)). In `basin_ls_pest_*`, values are unweighted HRU sums and `bpestb_y` is not reset at year-end ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
