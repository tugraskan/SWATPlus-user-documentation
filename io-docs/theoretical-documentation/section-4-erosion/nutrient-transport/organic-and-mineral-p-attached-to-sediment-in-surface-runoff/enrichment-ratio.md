# Enrichment Ratio

As surface runoff flows over the soil surface, water energy preferentially detaches and transports fine clay particles that carry a disproportionate share of sorbed phosphorus. Consequently, eroded sediment has a higher phosphorus concentration than the bulk surface soil layer.

The phosphorus enrichment ratio is defined as the ratio of the concentration of phosphorus transported with eroded sediment to the concentration of phosphorus in the top soil layer. By default, SWAT+ computes a daily CREAMS storm-event enrichment ratio from runoff sediment concentration (Menzel, 1980), unless the user provides a constant HRU override:

$$\varepsilon_{\text{P:sed}} = 0.78\,\left(conc_{\text{sed,surq}}\right)^{-0.2468} \qquad \text{4:2.4.3}$$

where $\varepsilon_{\text{P:sed}}$ is the phosphorus enrichment ratio (dimensionless) and $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$). Runoff sediment concentration is calculated from daily sediment yield and surface runoff:

$$conc_{\text{sed,surq}} = \frac{sed}{10\,area_{hru}\,Q_{\text{surf}}} \qquad \text{4:2.4.4}$$

where $sed$ is daily sediment yield (metric tons), $area_{hru}$ is HRU area (ha), and $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$).

### Source Code Implementation

**Classification: Direct implementation (uses shared `pest_enrsb` with phosphorus override in `nut_psed`).**

The daily CREAMS enrichment ratio `enratio` (Equations 4:2.4.3 and 4:2.4.4, capped at `3.0`) is computed once per storm event in `pest_enrsb` and documented in [Organic N Enrichment Ratio](../organic-n-in-surface-runoff/enrichment-ratio.md). Inside [`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L66-L70), SWAT+ overrides `enratio` whenever `hru(j)%hyd%erorgp` exceeds `0.001`:

```fortran
        if (hru(j)%hyd%erorgp > .001) then
          er = hru(j)%hyd%erorgp
        else
          er = enratio
        end if
```

Table 4:2-4: SWAT+ input variables that pertain to phosphorus enrichment.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\varepsilon_{\text{P:sed}}$ (calculated) | `enratio` | Computed daily in `pest_enrsb`, capped at `3.0`; see [Organic N Enrichment Ratio](../organic-n-in-surface-runoff/enrichment-ratio.md) |
| $\varepsilon_{\text{P:sed}}$ (user override) | `hru(j)%hyd%erorgp` | [orgp\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgp_enrich.md) in `hydrology.hyd` |
| $\rho_{b,1}$ ($\text{Mg/m}^{3}$) | `soil(j)%phys(1)%bd` | [bd](../../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` |
| $sed$ (metric tons), $area_{hru}$ (ha), $Q_{\text{surf}}$ (mm) | `sedyld(j)`, `hru(j)%area_ha`, `surfq(j)` | See [Sediment](../../sediment/README.md) and [Chapter 2:1](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |

### Related literature

Menzel (1980) derived the logarithmic enrichment relationship used in Equations 4:2.4.3 and 4:2.4.4 for the CREAMS model.

### Changes from SWAT 2009

Equations 4:2.4.3 and 4:2.4.4 are unchanged, with the phosphorus enrichment override `erorgp` moved from `.hru` to `hydrology.hyd` (`orgp_enrich`) and the CREAMS calculation shared through `pest_enrsb`.
