---
description: "Sorbed pesticide mass transported with eroded sediment in HRU output (kg/ha)."
---

# sed_kg/ha

**Code reference:** `hpestb_d(j)%pest(ipest)%sed` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_ls_pesticide_module.f90#L10); [sediment transport](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pest_pesty.f90#L28-L50)).

Daily pesticide mass lost with eroded sediment from soil layer 1 when `cs_soil(j)%ly(1)%pest(k) >= 0.0001` kg/ha. In [`pest_enrsb.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pest_enrsb.f90#L25-L34) and [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pest_pesty.f90#L35-L49), the enrichment ratio $E_r$ uses `hru(j)%hyd%erorgn` when `> 0.001` or the CREAMS enrichment ratio (capped at 3.0), and sediment pesticide loss is:

$$
C_p = \frac{100\,K_d\,M_1}{Z_1 + 10^{-10}}, \qquad M_{\text{sed}} = \min\!\left(M_1,\;\max\!\left(0,\;0.001\,\frac{Y_{\text{sed}}\,C_p\,E_r}{A_{\text{hru}}}\right)\right)
$$

where:
- $C_p$ is the sorbed concentration factor in layer 1, using $K_d = K_{\text{oc}}\,\text{cbn}_{1} / 100$ with $\text{cbn}_{1}$ the surface layer's percent organic carbon (`soil1(j)%cbn(1)`) and $Z_1 = \text{UL}_{1} + K_d\,\rho_{b,1}\,\Delta z_1$,
- $M_1$ is layer-1 pesticide mass (`kg/ha`),
- $Y_{\text{sed}}$ is daily sediment yield (`sedyld(j)`, `t`; zeroed if `< 1.e-4` t),
- $E_r$ is the enrichment ratio (dimensionless),
- $A_{\text{hru}}$ is HRU area (`ha`), and $M_{\text{sed}}$ is `sed_kg/ha` (`kg/ha`).

Active filter strips ([`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/smp_filter.f90#L238-L246)) and grassed waterways ([`smp_grass_wway.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/smp_grass_wway.f90#L232-L240)) reduce `sed` twice (`(1 - sed_remove/100)^2`), returning only the first deduction to layer 1 soil. The remaining `sed + surq` enters the surface hydrograph `obcs(icmd)%hd(3)%pest` times HRU area ([hydrograph builder](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_hyds.f90#L89-L174)).

**Unit:** `kg/ha`.

Monthly and yearly rows report period totals (omitting a trailing partial month in `_yr` and `_aa`), and average-annual rows divide by `time%yrs_prt` ([averaging operator](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_ls_pesticide_module.f90#L180)). In `basin_ls_pest_*`, values are unweighted HRU sums ([period rules](hru-landscape-pesticide-balance.md#reporting-periods)).

[Back to schema](hru-landscape-pesticide-balance.md).
