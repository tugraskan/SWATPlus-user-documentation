# Enrichment Ratio

As runoff flows over the soil surface, water energy preferentially detaches and transports fine clay particles over coarser sand and silt grains. Because soil organic carbon associates primarily with colloidal clay and silt fractions, eroded sediment typically has a higher organic carbon concentration than the bulk surface soil layer.

The carbon enrichment ratio is the ratio of the concentration of organic carbon transported with sediment to the concentration of organic carbon in the surface soil layer. SWAT+ computes a daily storm-event enrichment ratio from runoff sediment concentration using the logarithmic CREAMS relationship (Menzel, 1980):

$$\varepsilon_{\text{C:sed}} = 0.78\,\left(conc_{\text{sed,surq}}\right)^{-0.2468} \qquad \text{4:5.2.3}$$

where $\varepsilon_{\text{C:sed}}$ is the carbon enrichment ratio (dimensionless) and $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$). Runoff sediment concentration is calculated as:

$$conc_{\text{sed,surq}} = \frac{sed}{10\,area_{hru}\,Q_{\text{surf}}} \qquad \text{4:5.2.4}$$

where $sed$ is daily sediment yield (metric tons), $area_{hru}$ is HRU area (ha), and $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$).

### Source Code Implementation

**Classification: Direct implementation (uses shared `pest_enrsb` with no override in static carbon mode).**

The daily CREAMS enrichment ratio `enratio` (Equations 4:5.2.3 and 4:5.2.4, capped at `3.0`) is computed once per storm event in `pest_enrsb` and documented in [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md). Inside [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L38), `swr_subwq` imports `enratio` from `hru_module` and applies it directly to Equation 4:5.2.2 in static carbon mode (`cswat /= 2`; see [CBOD](README.md)), whereas under coupled carbon (`cswat == 2`), `org_c` bypasses `enratio` and reads `hsc_d(j)%sed_c` directly:

```fortran
      use hru_module, only : hru, ihru, qdr, sedorgn, surqno3, cbodu, doxq, chl_a, sedyld, enratio
```

Table 4:5-1: SWAT+ input variables that pertain to CBOD carbon enrichment.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $orgC_{\text{surf}}$ (%) | `soil1(j)%cbn(1)` | [carbon](../../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol` |
| $\varepsilon_{\text{C:sed}}$ | `enratio` | Computed daily in `pest_enrsb`, capped at `3.0`; see [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md) |
| $sed$ (metric tons), $area_{hru}$ (ha), $Q_{\text{surf}}$ (mm) | `sedyld(j)`, `hru(j)%area_ha`, `surfq(j)` | See [Sediment](../../sediment/README.md) and [Chapter 2:1](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |

### Related literature

Menzel (1980) derived the logarithmic CREAMS enrichment relationship used in Equations 4:5.2.3 and 4:5.2.4.

### Changes from SWAT 2009

Equations 4:5.2.3 and 4:5.2.4 remain unchanged in static soil carbon mode (`pest_enrsb` supplies `enratio`), whereas coupled `cswat == 2` simulations obtain eroded carbon directly from `nut_orgnc2` without using `enratio`.
