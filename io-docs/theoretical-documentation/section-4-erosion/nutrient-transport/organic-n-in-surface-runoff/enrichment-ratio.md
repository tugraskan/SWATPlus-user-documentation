# Enrichment Ratio

As surface runoff flows over the soil surface, water energy preferentially detaches and transports fine clay particles over coarser sand and silt grains. Because clay particles carry most sorbed organic nitrogen, phosphorus, pesticides, and organic carbon, eroded sediment has a higher nutrient or chemical concentration than the source soil surface layer.

The enrichment ratio is the ratio of the concentration of a sediment-bound constituent transported with eroded sediment to its concentration in the surface soil layer. SWAT+ computes a daily storm-event enrichment ratio from the concentration of sediment in surface runoff using the logarithmic CREAMS relationship (Menzel, 1980), unless the user specifies a constant enrichment ratio override on the HRU:

$$\varepsilon = 0.78\,\left(conc_{\text{sed,surq}}\right)^{-0.2468} \qquad \text{4:2.2.3}$$

where:

* $\varepsilon$ is the sediment enrichment ratio (dimensionless), and
* $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$).

Runoff sediment concentration is calculated from daily sediment yield and surface runoff:

$$conc_{\text{sed,surq}} = \frac{sed}{10\,area_{hru}\,Q_{\text{surf}}} \qquad \text{4:2.2.4}$$

where:

* $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$),
* $sed$ is daily sediment yield (metric tons),
* $area_{hru}$ is HRU area (ha), and
* $Q_{\text{surf}}$ is daily surface runoff ($\text{mm H}_{2}\text{O}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| CREAMS enrichment ratio | 4:2.2.3 | Direct (`pest_enrsb`). Evaluates `0.78 * cy ** (-0.2468)` when `cy > 1.e-6` and caps `enratio` at `3.0`. |
| Runoff sediment concentration | 4:2.2.4 | Direct (`pest_enrsb`). Zeroes `sedyld` and particle yields below `1.e-4` metric tons and adds `1.e-6` to the denominator. |
| Organic N override | — | Direct (`nut_orgn` and `nut_orgnc2`). Uses `hru(j)%hyd%erorgn` instead of `enratio` when `erorgn > 0.001`. |

This page is the single owner in Section 4 for the daily CREAMS enrichment ratio calculation (`pest_enrsb`), which computes `enratio` once per storm event before `nut_orgn`/`nut_orgnc2`, `nut_psed`, and `pest_pesty` execute (capped at `3.0`). Override checks for individual nutrients and pesticides are owned on their respective pages ([Phosphorus Enrichment Ratio](../organic-and-mineral-p-attached-to-sediment-in-surface-runoff/enrichment-ratio.md), [Pesticide Enrichment Ratio](../../pesticide-transport/transport-of-sorbed-pesticide/enrichment-ratio.md), [Bacteria Enrichment Ratio](../../bacteria-transport/bacteria-attached-to-sediment-in-surface-runoff/enrichment-ratio.md), and [CBOD Enrichment Ratio](../../water-quality-parameters/carbonaceous-biological-oxygen-demand/enrichment-ratio.md)).

The CREAMS enrichment ratio is computed daily in [`pest_enrsb.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_enrsb.f90#L16-L34):

[`pest_enrsb.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_enrsb.f90#L16-L34)

```fortran
      if (sedyld(j) < 1.e-4) then
        sedyld(j) = 0.0
        sanyld(j) = 0.0
        silyld(j) = 0.0
        clayld(j) = 0.0
        sagyld(j) = 0.0
        lagyld(j) = 0.0
      endif

      !! CREAMS method for calculating enrichment ratio
      cy = .1 * sedyld(j) / (hru(j)%area_ha * surfq(j) + 1.e-6)
      if (cy > 1.e-6) then
        enratio = .78 * cy ** (-.2468)
      else
        enratio = 0.
      endif

      if (enratio > 3.0) enratio = 3.0
```

Notice in [`pest_enrsb.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_enrsb.f90#L26) that `.1 * sedyld / (area_ha * surfq)` equals Equation 4:2.2.4 (`1 / 10`), zeroing `sedyld` and particle-size fractions below `1.e-4` metric tons and capping `enratio` at `3.0`. User-specified organic N override `hru(j)%hyd%erorgn` (`> 0.001`) replaces `enratio` inside [`nut_orgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgn.f90#L38-L42) and [`nut_orgnc2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgnc2.f90#L70-L74) (documented in [Organic N in Surface Runoff](README.md)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\varepsilon$ (calculated) | `enratio` (or `hru(j)%hyd%erorgn` override via [orgn\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgn_enrich.md) in `hydrology.hyd`) | Computed daily in `pest_enrsb`, capped at `3.0` |
| $conc_{\text{sed,surq}}$ | `cy` | Runoff sediment concentration in `pest_enrsb` ($\text{Mg sediment/m}^{3}\text{ H}_{2}\text{O}$) |
| $sed$ | `sedyld(j)` | Daily HRU sediment yield (metric tons); see [Chapter 4:1](../../sediment/README.md) |
| $area_{hru}$ | `hru(j)%area_ha` | HRU area (ha) |
| $Q_{\text{surf}}$ | `surfq(j)` | Surface runoff depth ($\text{mm H}_{2}\text{O}$); see [Chapter 2:1](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |

### Changes from SWAT 2009

Equations 4:2.2.3 and 4:2.2.4 are unchanged, with the enrichment ratio override `erorgn` moved from `.hru` to `hydrology.hyd` (`orgn_enrich`) and `pest_enrsb` serving as the shared daily routine across nutrients, pesticides, bacteria, and CBOD.

### Related literature

* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A field scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.2, Eqs. 4:2.2.3–4:2.2.4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
