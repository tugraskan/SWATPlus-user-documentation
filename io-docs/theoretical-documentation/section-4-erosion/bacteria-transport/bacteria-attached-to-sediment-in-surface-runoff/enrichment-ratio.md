# Enrichment Ratio

The bacteria enrichment ratio is defined as the ratio of the concentration of bacteria transported with eroded sediment to the concentration of bacteria attached to soil particles in the surface soil layer. SWAT+ computes a daily storm-event enrichment ratio from runoff sediment concentration using the logarithmic CREAMS relationship (Menzel, 1980):

$$\varepsilon_{\text{bact:sed}} = 0.78\,\left(conc_{\text{sed,surq}}\right)^{-0.2468} \qquad \text{4:4.2.5}$$

where:

* $\varepsilon_{\text{bact:sed}}$ is the bacteria enrichment ratio (dimensionless), and
* $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$).

Runoff sediment concentration is calculated from daily sediment yield and surface runoff:

$$conc_{\text{sed,surq}} = \frac{sed}{10\,area_{hru}\,Q_{\text{surf}}} \qquad \text{4:4.2.6}$$

where:

* $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$),
* $sed$ is daily sediment yield (metric tons),
* $area_{hru}$ is HRU area (hectares), and
* $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| CREAMS enrichment ratio and runoff sediment concentration | 4:4.2.5–4:4.2.6 | Direct (`pest_enrsb`). Evaluates shared `enratio` (capped at `3.0`); see [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md). |
| Bacteria enrichment application | — | Direct (`path_ls_runoff`). Consumes `enratio` directly when `enratio > 0.` with no HRU override input. |

The daily CREAMS enrichment ratio `enratio` (Equations 4:4.2.5 and 4:4.2.6, capped at `3.0`) is computed once per storm event in `pest_enrsb` and documented in [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md). Unlike nutrients and sorbed pesticides, [`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L33-L38) uses `enratio` directly whenever positive, with no HRU override input:

[`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L33-L38)

```fortran
        if (enratio > 0.) then
          cpath = (1. - path_kd) * cs_soil(j)%ly(1)%path(ipath) * enratio / soil(j)%phys(1)%conv_wt
          hpath_bal(j)%path(ipath)%sed = .0001 * cpath * sedyld(j) / (hru(j)%area_ha + 1.e-6)
          hpath_bal(j)%path(ipath)%sed = Min(hpath_bal(j)%path(ipath)%sed, cs_soil(j)%ly(1)%path(ipath))
          cs_soil(j)%ly(1)%path(ipath) = cs_soil(j)%ly(1)%path(ipath) - hpath_bal(j)%path(ipath)%sed
        end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\varepsilon_{\text{bact:sed}}$ | `enratio` | Computed daily in `pest_enrsb`, capped at `3.0`; see [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md) |
| $conc_{\text{sed,surq}}$ | `cy` | Runoff sediment concentration in `pest_enrsb` ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$) |
| $sed$ | `sedyld(j)` | Daily HRU sediment yield (metric tons); see [Chapter 4:1](../../sediment/README.md) |
| $area_{hru}$ | `hru(j)%area_ha` | HRU area (ha) |
| $Q_{\text{surf}}$ | `surfq(j)` | Surface runoff depth ($\text{mm H}_{2}\text{O}$); see [Chapter 2:1](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |

### Changes from SWAT 2009

Equations 4:4.2.5 and 4:4.2.6 remain unchanged, executed through the shared daily `pest_enrsb` routine and consumed directly by `path_ls_runoff` without an enrichment override input.

### Related literature

* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A field scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:4.2, Eqs. 4:4.2.5–4:4.2.6. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
