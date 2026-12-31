# Enrichment Ratio

As surface runoff flows over the soil surface, part of the water's energy is used to pick up and transport soil particles. The smaller particles weigh less and are more easily transported than coarser particles. When the particle size distribution of the transported sediment is compared to that of the soil surface layer, the sediment load to the main channel has a greater proportion of clay-sized particles. In other words, the sediment load is enriched in clay particles. Organic nitrogen in the soil is attached primarily to colloidal (clay) particles, so the sediment load will also contain a greater proportion or concentration of organic nitrogen than that found in the soil surface layer.

The enrichment ratio is defined as the ratio of the concentration of organic nitrogen transported with the sediment to the concentration in the soil surface layer. SWAT+ calculates an enrichment ratio for each storm event, or allows the user to define an enrichment ratio for organic nitrogen that is used for all storms during the simulation. To calculate the enrichment ratio, SWAT+ uses a relationship described by Menzel (1980) in which the enrichment ratio is logarithmically related to sediment concentration:

$$\varepsilon = 0.78\,\left(conc_{\text{sed,surq}}\right)^{-0.2468} \qquad \text{4:2.2.3}$$

where:

* $\varepsilon$ is the enrichment ratio (dimensionless), and
* $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff (metric tons/$\text{m}^{3}$).

The enrichment ratio becomes smaller as the sediment concentration increases. The concentration of sediment in surface runoff is calculated:

$$conc_{\text{sed,surq}} = \frac{sed}{10\,\text{area}_{\text{hru}}\,Q_{\text{surf}}} \qquad \text{4:2.2.4}$$

where:

* $conc_{\text{sed,surq}}$ is the concentration of sediment in surface runoff (metric tons/$\text{m}^{3}$),
* $sed$ is the sediment yield on a given day (metric tons),
* $\text{area}_{\text{hru}}$ is the HRU area (ha), and
* $Q_{\text{surf}}$ is the amount of surface runoff on a given day (mm H2O).

The same calculated ratio is used for [phosphorus](../organic-and-mineral-p-attached-to-sediment-in-surface-runoff/enrichment-ratio.md), [pesticides](../../pesticide-transport/transport-of-sorbed-pesticide/enrichment-ratio.md), [bacteria](../../bacteria-transport/bacteria-attached-to-sediment-in-surface-runoff/enrichment-ratio.md), and [organic carbon](../../water-quality-parameters/carbonaceous-biological-oxygen-demand/enrichment-ratio.md). Those pages describe any differences.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Enrichment ratio | 4:2.2.3 | Direct. The calculated ratio cannot exceed 3. |
| Sediment concentration in surface runoff | 4:2.2.4 | Direct. |

The ratio is calculated once a day, on days with [surface runoff and rain or snowmelt](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L524-L526), before nutrients and pesticides are removed with sediment:

[`pest_enrsb.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_enrsb.f90#L16-L33)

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

A daily sediment yield below 0.0001 metric tons is set to zero first, so no constituents leave with that sediment. The upper limit of 3 is reached when the concentration is below about 0.0043 metric tons/$\text{m}^{3}$ (4.3 g/L). There is no lower limit, so the calculated ratio falls below 1 when the concentration is above about 0.37 metric tons/$\text{m}^{3}$.

For organic nitrogen, a value of [orgn\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgn_enrich.md) in `hydrology.hyd` greater than 0.001 [replaces the calculated ratio](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_orgn.f90#L38-L42) every day. The limit of 3 does not apply to it. A value of 0 keeps the calculated ratio.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\varepsilon$ | `enratio` | Calculated from the equation above |
| $conc_{\text{sed,surq}}$ | `cy` | Calculated from the equation above |
| $sed$ | `sedyld(j)` | Calculated daily; see [Sediment](../../sediment/README.md) |
| $\text{area}_{\text{hru}}$ | `hru(j)%area_ha` | Input: [area](../../../../introduction-1/connectivity/hru.con/area.md) in `hru.con` |
| $Q_{\text{surf}}$ | `surfq(j)` | Calculated daily; see [Surface Runoff](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |

### Changes from SWAT 2009

* The equations are the same. The upper limit of 3 is not described in the SWAT 2009 report.

### Related literature

* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A field scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.2.1, Eqs. 4:2.2.3–4:2.2.4, pp. 271–272. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=296)
