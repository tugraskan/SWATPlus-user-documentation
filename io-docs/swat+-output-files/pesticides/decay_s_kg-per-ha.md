---
description: "Daily pesticide decay loss summed across all soil layers in HRU and landscape output (kg/ha)."
---

# decay_s_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%decay_s` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L17); [soil decay](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_decay.f90#L46-L69)).

Daily mass of pesticide lost by degradation across all soil layers with initial layer mass `> 1.e-12` kg/ha. In [`pest_decay.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_decay.f90#L49-L57), when `bsn_prm%temp_decay == 1` each layer $l$ uses [`pest_tempdecay_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_tempdecay_module.f90#L32-L36) with `soil_hlife` and layer temperature `soil(j)%phys(l)%tmp` (`Q10 = 2.58`); otherwise constant `pestcp%decay_s` applies:

$$
k_{s,T,l} = \exp\!\left(-\frac{0.693}{\text{HL}_{25}\,2.58^{(25 - T_l)/10}}\right), \qquad \Delta M_s = \sum_{l=1}^{n_{\text{ly}}} M_{\text{soil},l}\,(1 - k_{s,T,l})
$$

where:
- $k_{s,T,l}$ is the daily soil survival factor in layer $l$ (dimensionless, equal to `pestcp%decay_s` when `temp_decay /= 1`),
- $\text{HL}_{25}$ is `soil_hlife` at 25 °C (days),
- $T_l$ is layer $l$ soil temperature (`soil(j)%phys(l)%tmp`, °C),
- $M_{\text{soil},l}$ is the pre-decay pesticide mass in soil layer $l$ (`kg/ha`),
- $\Delta M_s$ is the total daily soil decay (`decay_s_kg/ha`, `kg/ha`).

**Unit:** `kg/ha`.

Monthly and yearly rows report period totals (omitting a final partial month in `_yr` and `_aa`), and average-annual rows divide by `time%yrs_prt` ([division operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L162); [averaging operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L187)). In `basin_ls_pest_*`, values are unweighted HRU sums and `bpestb_y` is not reset at year-end ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
