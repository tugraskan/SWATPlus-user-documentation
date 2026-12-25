# Enrichment Ratio

As surface runoff flows over the soil surface, water energy preferentially detaches and transports fine clay particles over coarser sand and silt grains. Because sorbed pesticides bind predominantly to clay and colloidal organic matter, eroded sediment has a higher pesticide concentration than the bulk surface soil layer.

The pesticide enrichment ratio is defined as the ratio of the concentration of sorbed pesticide transported with eroded sediment to the concentration in the surface soil layer. By default, SWAT+ computes a daily CREAMS storm-event enrichment ratio from runoff sediment concentration (Menzel, 1980), unless a constant HRU override is specified:

$$\varepsilon_{\text{pst:sed}} = 0.78\,\left(conc_{\text{sed,surq}}\right)^{-0.2468} \qquad \text{4:3.3.5}$$

where:

* $\varepsilon_{\text{pst:sed}}$ is the pesticide enrichment ratio (dimensionless), and
* $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$).

Runoff sediment concentration is calculated from daily sediment yield and surface runoff:

$$conc_{\text{sed,surq}} = \frac{sed}{10\,area_{hru}\,Q_{\text{surf}}} \qquad \text{4:3.3.6}$$

where:

* $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$),
* $sed$ is daily sediment yield (metric tons),
* $area_{hru}$ is HRU area (ha), and
* $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| CREAMS enrichment ratio and runoff sediment concentration | 4:3.3.5–4:3.3.6 | Direct (`pest_enrsb`). Evaluates shared `enratio` (capped at `3.0`); see [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md). |
| Pesticide enrichment override | — | Divergent (`pest_pesty`). Checks HRU organic-N override `hru(j)%hyd%erorgn > 0.001` instead of a dedicated pesticide enrichment parameter. |

The daily CREAMS enrichment ratio `enratio` (Equations 4:3.3.5 and 4:3.3.6, capped at `3.0`) is computed once per storm event in `pest_enrsb` and documented in [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md). Inside [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L40-L44), SWAT+ checks the HRU organic-N enrichment override `hru(j)%hyd%erorgn` (`> 0.001`) instead of a separate pesticide enrichment input (`PSTENR` is absent in SWAT+):

[`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L40-L44)

```fortran
            if (hru(j)%hyd%erorgn > .001) then
              er = hru(j)%hyd%erorgn
            else
              er = enratio
            end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\varepsilon_{\text{pst:sed}}$ | `er` (`hru(j)%hyd%erorgn` if `> 0.001`, else `enratio`) | [orgn\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgn_enrich.md) in `hydrology.hyd`, or `pest_enrsb` |
| $conc_{\text{sed,surq}}$ | `cy` | Runoff sediment concentration in `pest_enrsb` ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$) |
| $sed$ | `sedyld(j)` | Daily HRU sediment yield (metric tons); see [Chapter 4:1](../../sediment/README.md) |
| $area_{hru}$ | `hru(j)%area_ha` | HRU area (ha) |
| $Q_{\text{surf}}$ | `surfq(j)` | Surface runoff depth ($\text{mm H}_{2}\text{O}$); see [Chapter 2:1](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |

### Changes from SWAT 2009

Equations 4:3.3.5 and 4:3.3.6 remain unchanged via the shared `pest_enrsb` routine, but SWAT+ removes the `.chm` `PSTENR` input and instead reuses `hru(j)%hyd%erorgn` (`orgn_enrich` in `hydrology.hyd`) inside `pest_pesty`.

### Related literature

* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A field scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:3.3, Eqs. 4:3.3.5–4:3.3.6. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
