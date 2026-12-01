---
description: "Daily pesticide decay loss on plant foliage in HRU and landscape output (kg/ha)."
---

# decay_f_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%decay_f` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L18); [foliar decay](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_decay.f90#L73-L85)).

Daily mass of pesticide lost by degradation on plant foliage, summed across all plants on the HRU with initial foliar mass `> 1.e-12` kg/ha. In [`pest_decay.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_decay.f90#L76-L85), when `bsn_prm%temp_decay == 1` the daily survival factor $k_{f,T}$ is adjusted via [`pest_tempdecay_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_tempdecay_module.f90#L32-L36) using `foliar_hlife` and surface soil temperature `soil(j)%phys(1)%tmp` (`Q10 = 2.58`); otherwise the constant `pestcp%decay_f` is used:

$$
k_{f,T} = \exp\!\left(-\frac{0.693}{\text{HL}_{25}\,2.58^{(25 - T_1)/10}}\right), \qquad \Delta M_f = \sum_{i=1}^{n_{\text{pl}}} M_{\text{on},i}\,(1 - k_{f,T})
$$

where:
- $k_{f,T}$ is the daily foliar survival factor (dimensionless, equal to `pestcp%decay_f` when `temp_decay /= 1`),
- $\text{HL}_{25}$ is `foliar_hlife` at 25 °C (days),
- $T_1$ is top-layer soil temperature (`soil(j)%phys(1)%tmp`, °C),
- $M_{\text{on},i}$ is the pre-decay foliar pesticide mass on plant $i$ (`kg/ha`),
- $\Delta M_f$ is the total daily foliar decay (`decay_f_kg/ha`, `kg/ha`).

**Unit:** `kg/ha`.

Monthly and yearly rows report period totals (omitting a final partial month in `_yr` and `_aa`), and average-annual rows divide by `time%yrs_prt` ([division operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L163); [averaging operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L188)). In `basin_ls_pest_*`, values are unweighted HRU sums and `bpestb_y` is not reset at year-end ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
