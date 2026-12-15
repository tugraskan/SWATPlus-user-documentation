# Enrichment Ratio

The bacteria enrichment ratio is defined as the ratio of the concentration of bacteria transported with eroded sediment to the concentration of bacteria attached to soil particles in the surface soil layer. SWAT+ computes a daily storm-event enrichment ratio from runoff sediment concentration using the logarithmic CREAMS relationship (Menzel, 1980):

$$\varepsilon_{\text{bact:sed}} = 0.78\,\left(conc_{\text{sed,surq}}\right)^{-0.2468} \qquad \text{4:4.2.5}$$

where $\varepsilon_{\text{bact:sed}}$ is the bacteria enrichment ratio (dimensionless) and $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$). Runoff sediment concentration is calculated as:

$$conc_{\text{sed,surq}} = \frac{sed}{10\,area_{hru}\,Q_{\text{surf}}} \qquad \text{4:4.2.6}$$

where $sed$ is daily sediment yield (metric tons), $area_{hru}$ is HRU area (ha), and $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$).

### Source Code Implementation

**Classification: Direct implementation (uses shared `pest_enrsb` with no override).**

The daily CREAMS enrichment ratio `enratio` (Equations 4:4.2.5 and 4:4.2.6, capped at `3.0`) is computed once per storm event in `pest_enrsb` and documented in [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md). Unlike nutrients and sorbed pesticides, [`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L33) uses `enratio` directly whenever positive, with no HRU override input:

```fortran
        if (enratio > 0.) then
```

Table 4:4-2: SWAT+ input variables that pertain to loading of bacteria attached to sediment.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\varepsilon_{\text{bact:sed}}$ (calculated) | `enratio` | Computed daily in `pest_enrsb`, capped at `3.0`; see [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md) |
| $\rho_b$ ($\text{Mg/m}^{3}$) | `soil(j)%phys(1)%bd` | [bd](../../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` |
| $sed$ (metric tons), $area_{hru}$ (ha), $Q_{\text{surf}}$ (mm) | `sedyld(j)`, `hru(j)%area_ha`, `surfq(j)` | See [Sediment](../../sediment/README.md) and [Chapter 2:1](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |

### Related literature

Menzel (1980) derived the logarithmic CREAMS enrichment equation applied in Equations 4:4.2.5 and 4:4.2.6.

### Changes from SWAT 2009

Equations 4:4.2.5 and 4:4.2.6 remain unchanged, executed through the shared daily `pest_enrsb` routine and consumed directly by `path_ls_runoff` without an enrichment override input.
