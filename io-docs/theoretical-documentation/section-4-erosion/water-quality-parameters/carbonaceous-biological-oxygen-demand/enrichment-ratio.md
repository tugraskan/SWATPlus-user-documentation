# Enrichment Ratio

As runoff flows over the soil surface, water energy preferentially detaches and transports fine clay particles over coarser sand and silt grains. Because soil organic carbon associates primarily with colloidal clay and silt fractions, eroded sediment typically has a higher organic carbon concentration than the bulk surface soil layer.

The carbon enrichment ratio is the ratio of the concentration of organic carbon transported with sediment to the concentration of organic carbon in the surface soil layer. SWAT+ computes a daily storm-event enrichment ratio from runoff sediment concentration using the logarithmic CREAMS relationship (Menzel, 1980):

$$\varepsilon_{\text{C:sed}} = 0.78\,\left(conc_{\text{sed,surq}}\right)^{-0.2468} \qquad \text{4:5.2.3}$$

where:

* $\varepsilon_{\text{C:sed}}$ is the carbon enrichment ratio (dimensionless), and
* $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$).

Runoff sediment concentration is calculated as:

$$conc_{\text{sed,surq}} = \frac{sed}{10\,area_{hru}\,Q_{\text{surf}}} \qquad \text{4:5.2.4}$$

where:

* $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$),
* $sed$ is daily sediment yield (metric tons),
* $area_{hru}$ is HRU area (hectares), and
* $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| CREAMS enrichment ratio and runoff sediment concentration | 4:5.2.3–4:5.2.4 | Direct (`pest_enrsb`). Evaluates shared `enratio` (capped at `3.0`); see [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md). |
| Carbon enrichment application | — | Dual-mode (`swr_subwq`). Applies `enratio` directly without override when `cswat /= 2`; bypassed when `cswat == 2`. |

The daily CREAMS enrichment ratio `enratio` (Equations 4:5.2.3 and 4:5.2.4, capped at `3.0`) is computed once per storm event in `pest_enrsb` and documented in [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md). Inside [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L78-L84), `swr_subwq` applies `enratio` directly to Equation 4:5.2.2 in static soil carbon mode (`cswat /= 2`), whereas under coupled carbon (`bsn_cc%cswat == 2`), `org_c` bypasses `enratio` and reads `hsc_d(j)%sed_c` from `nut_orgnc2` directly:

[`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L78-L84)

```fortran
          org_c = (soil1(j)%cbn(1) / 100.) * enratio * sedyld(j) * 1000.

          !!add by zhang
          !!========================
          if (bsn_cc%cswat == 2 ) then
            org_c = hsc_d(j)%sed_c * hru(j)%area_ha
          end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\varepsilon_{\text{C:sed}}$ | `enratio` | Computed daily in `pest_enrsb`, capped at `3.0`; see [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md) |
| $conc_{\text{sed,surq}}$ | `cy` | Runoff sediment concentration in `pest_enrsb` ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$) |
| $sed$ | `sedyld(j)` | Daily HRU sediment yield (metric tons); see [Chapter 4:1](../../sediment/README.md) |
| $area_{hru}$ | `hru(j)%area_ha` | HRU area (ha) |
| $Q_{\text{surf}}$ | `surfq(j)` | Surface runoff depth ($\text{mm H}_{2}\text{O}$); see [Chapter 2:1](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |

### Changes from SWAT 2009

Equations 4:5.2.3 and 4:5.2.4 remain unchanged in static soil carbon mode (`pest_enrsb` supplies `enratio`), whereas coupled `cswat == 2` simulations obtain eroded carbon directly from `nut_orgnc2` without using `enratio`.

### Related literature

* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A field scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:5.2, Eqs. 4:5.2.3–4:5.2.4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
