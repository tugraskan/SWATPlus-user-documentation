---
description: "Dissolved pesticide mass exported in surface runoff from layer 1 in HRU output (kg/ha)."
---

# surq_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%surq` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L11); [leaching and runoff](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_lch.f90#L44-L67)).

Dissolved pesticide removed from soil layer 1 (`ly == 1`) by surface runoff (`surfq(j) > 0.`) when `cs_soil(j)%ly(1)%pest(k) >= 0.0001` kg/ha and total layer flow `vf > 0.`. In [`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pest_lch.f90#L44-L67):

$$
K_d = \frac{K_{\text{oc}}\,C_{\text{oc},1}}{100}, \qquad Z_1 = \text{UL}_1 + K_d\,\rho_{b,1}\,\Delta z_1
$$

$$
c_o = \min\!\left(\frac{S}{100},\;\frac{M_1 \left(1 - \exp\!\left(-\frac{v_f}{Z_1 + 10^{-6}}\right)\right)}{v_f}\right), \qquad M_{\text{surq}} = \min\!\left(M_1,\;\beta_{\text{perc}}\,c_o\,Q_{\text{surf}}\right)
$$

where:
- $K_d$ is the linear sorption coefficient in layer 1 (`(mg/kg)/(mg/L)`), from $K_{\text{oc}}$ (`pestdb%koc`) and organic carbon $C_{\text{oc},1}$ (`soil1%cbn(1)`, `%`),
- $Z_1$ is the combined water-and-soil storage depth (`mm`), from upper-limit porosity $\text{UL}_{1}$, bulk density $\rho_{b,1}$, and thickness $\Delta z_1$,
- $v_f = Q_{\text{prk},1} + Q_{\text{flat},1} + Q_{\text{surf}}$ (`+ Q_tile` if `ldrain == 1`, `mm`),
- $c_o$ is dissolved concentration capped by pesticide solubility $S / 100$ (`kg/(mm ha)`),
- $\beta_{\text{perc}}$ is the pesticide percolation coefficient (`bsn_prm%percop`),
- $M_{\text{surq}}$ is surface runoff loss (`surq_kg/ha`, `kg/ha`) from layer mass $M_1$.

When filter strips ([`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_filter.f90#L238-L246)) or grassed waterways ([`smp_grass_wway.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/smp_grass_wway.f90#L232-L240)) are active, both routines reduce `surq` twice—first subtracting `filt_surq` (returned to layer 1 soil) and then multiplying again by `1 - surq_remove/100` or `surq_frac`. The resulting `surq + sed` enters the surface hydrograph `obcs(icmd)%hd(3)%pest` times HRU area ([hydrograph builder](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L89-L174)).

**Unit:** `kg/ha`.

Monthly and yearly rows report period totals (omitting a trailing partial month in `_yr` and `_aa`), and average-annual rows divide by `time%yrs_prt` ([averaging operator](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pesticide_module.f90#L181)). In `basin_ls_pest_*`, values are unweighted HRU sums and `bpestb_y` is not reset at year-end ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
