# Enrichment Ratio

As surface runoff flows over the soil surface, water energy preferentially detaches and transports fine clay particles that carry a disproportionate share of sorbed phosphorus. Consequently, eroded sediment has a higher phosphorus concentration than the bulk surface soil layer.

The phosphorus enrichment ratio is defined as the ratio of the concentration of phosphorus transported with eroded sediment to the concentration of phosphorus in the top soil layer. By default, SWAT+ computes a daily CREAMS storm-event enrichment ratio from runoff sediment concentration (Menzel, 1980), unless the user provides a constant HRU override:

$$\varepsilon_{\text{P:sed}} = 0.78\,\left(conc_{\text{sed,surq}}\right)^{-0.2468} \qquad \text{4:2.4.3}$$

where:

* $\varepsilon_{\text{P:sed}}$ is the phosphorus enrichment ratio (dimensionless), and
* $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$).

Runoff sediment concentration is calculated from daily sediment yield and surface runoff:

$$conc_{\text{sed,surq}} = \frac{sed}{10\,area_{hru}\,Q_{\text{surf}}} \qquad \text{4:2.4.4}$$

where:

* $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$),
* $sed$ is daily sediment yield (metric tons),
* $area_{hru}$ is HRU area (ha), and
* $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| CREAMS enrichment ratio and runoff sediment concentration | 4:2.4.3–4:2.4.4 | Direct (`pest_enrsb`). Evaluates shared `enratio` (capped at `3.0`); see [Organic N Enrichment Ratio](../organic-n-in-surface-runoff/enrichment-ratio.md). |
| Phosphorus enrichment override | — | Direct (`nut_psed`). Replaces `enratio` with `hru(j)%hyd%erorgp` whenever `erorgp > 0.001`. |

The daily CREAMS enrichment ratio `enratio` (Equations 4:2.4.3 and 4:2.4.4, capped at `3.0`) is computed once per storm event in `pest_enrsb` and documented in [Organic N Enrichment Ratio](../organic-n-in-surface-runoff/enrichment-ratio.md). Inside [`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L66-L70), SWAT+ overrides `enratio` whenever `hru(j)%hyd%erorgp` exceeds `0.001`:

[`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L66-L70)

```fortran
        if (hru(j)%hyd%erorgp > .001) then
          er = hru(j)%hyd%erorgp
        else
          er = enratio
        end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\varepsilon_{\text{P:sed}}$ | `er` (`hru(j)%hyd%erorgp` if `> 0.001`, else `enratio`) | [orgp\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgp_enrich.md) in `hydrology.hyd`, or `pest_enrsb` |
| $conc_{\text{sed,surq}}$ | `cy` | Runoff sediment concentration in `pest_enrsb` ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$) |
| $sed$ | `sedyld(j)` | Daily HRU sediment yield (metric tons); see [Chapter 4:1](../../sediment/README.md) |
| $area_{hru}$ | `hru(j)%area_ha` | HRU area (ha) |
| $Q_{\text{surf}}$ | `surfq(j)` | Surface runoff depth ($\text{mm H}_{2}\text{O}$); see [Chapter 2:1](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |

### Changes from SWAT 2009

Equations 4:2.4.3 and 4:2.4.4 are unchanged, with the phosphorus enrichment override `erorgp` moved from `.hru` to `hydrology.hyd` (`orgp_enrich`) and the CREAMS calculation shared through `pest_enrsb`.

### Related literature

* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A field scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.4, Eqs. 4:2.4.3–4:2.4.4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
