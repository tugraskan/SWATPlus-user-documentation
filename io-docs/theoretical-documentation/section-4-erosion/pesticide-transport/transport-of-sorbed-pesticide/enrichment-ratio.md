# Enrichment Ratio

As surface runoff flows over the soil surface, water energy preferentially detaches and transports fine clay particles over coarser sand and silt grains. Because sorbed pesticides bind predominantly to clay and colloidal organic matter, eroded sediment has a higher pesticide concentration than the bulk surface soil layer.

The pesticide enrichment ratio is defined as the ratio of the concentration of sorbed pesticide transported with eroded sediment to the concentration in the surface soil layer. By default, SWAT+ computes a daily CREAMS storm-event enrichment ratio from runoff sediment concentration (Menzel, 1980), unless a constant HRU override is specified:

$$\varepsilon_{\text{pst:sed}} = 0.78\,\left(conc_{\text{sed,surq}}\right)^{-0.2468} \qquad \text{4:3.3.5}$$

where $\varepsilon_{\text{pst:sed}}$ is the pesticide enrichment ratio (dimensionless) and $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$). Runoff sediment concentration is calculated from daily sediment yield and surface runoff:

$$conc_{\text{sed,surq}} = \frac{sed}{10\,area_{hru}\,Q_{\text{surf}}} \qquad \text{4:3.3.6}$$

where $sed$ is daily sediment yield (metric tons), $area_{hru}$ is HRU area (ha), and $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$).

### Source Code Implementation

**Classification: Modified implementation (shared `pest_enrsb`; pesticide routine checks `erorgn` override).**

The daily CREAMS enrichment ratio `enratio` (Equations 4:3.3.5 and 4:3.3.6, capped at `3.0`) is computed once per storm event in `pest_enrsb` and documented in [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md). Inside [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L40-L44), SWAT+ checks the HRU organic-N enrichment override `hru(j)%hyd%erorgn` (`> 0.001`) instead of a separate pesticide enrichment input (`PSTENR` is absent in SWAT+):

```fortran
            if (hru(j)%hyd%erorgn > .001) then
              er = hru(j)%hyd%erorgn
            else
              er = enratio
            end if
```

Table 4:3-3: SWAT+ input variables that pertain to sorbed pesticide enrichment.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\varepsilon_{\text{pst:sed}}$ (calculated) | `enratio` | Computed daily in `pest_enrsb`, capped at `3.0`; see [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md) |
| $\varepsilon_{\text{pst:sed}}$ (override) | `hru(j)%hyd%erorgn` | [orgn\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgn_enrich.md) in `hydrology.hyd` (`pest_pesty` reads `erorgn`) |
| $\rho_{b,1}$ ($\text{Mg/m}^{3}$) | `soil(j)%phys(1)%bd` | [bd](../../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` |
| $sed$ (metric tons), $area_{hru}$ (ha), $Q_{\text{surf}}$ (mm) | `sedyld(j)`, `hru(j)%area_ha`, `surfq(j)` | See [Sediment](../../sediment/README.md) and [Chapter 2:1](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |

### Related literature

Menzel (1980) derived the CREAMS logarithmic enrichment equation used in Equations 4:3.3.5 and 4:3.3.6.

### Changes from SWAT 2009

Equations 4:3.3.5 and 4:3.3.6 remain unchanged via the shared `pest_enrsb` routine, but SWAT+ removes the `.chm` `PSTENR` input and instead reuses `hru(j)%hyd%erorgn` (`orgn_enrich` in `hydrology.hyd`) inside `pest_pesty`.
