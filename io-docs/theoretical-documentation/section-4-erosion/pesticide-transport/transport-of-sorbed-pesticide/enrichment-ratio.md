# Enrichment Ratio

As surface runoff flows over the soil surface, water energy preferentially detaches and transports fine clay particles over coarser sand and silt grains. Because sorbed pesticides bind predominantly to clay and colloidal organic matter, eroded sediment has a higher pesticide concentration than the bulk surface soil layer.

The pesticide enrichment ratio, $\varepsilon_{\text{pst:sed}}$, is defined as the ratio of the concentration of sorbed pesticide transported with eroded sediment to its concentration in the surface soil layer. By default, SWAT+ uses the shared daily storm-event CREAMS enrichment ratio calculated from runoff sediment concentration (Menzel, 1980), documented in Equations 4:2.2.6–4:2.2.7 on [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md). When a user supplies a constant enrichment ratio override greater than $0.001$ for an HRU, that value replaces the calculated daily ratio for all storms in the simulation.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| CREAMS enrichment ratio and runoff sediment concentration | — | Cross-referenced process (owned in [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md), Eqs. 4:2.2.6–4:2.2.7). Evaluates shared `enratio` (capped at `3.0`) in `pest_enrsb`. |
| Pesticide enrichment override | — | Divergent ([`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L40-L44)). Checks HRU organic-N override `hru(j)%hyd%erorgn > 0.001` instead of a dedicated pesticide enrichment parameter. |

The daily CREAMS enrichment ratio `enratio` is computed once per storm event in [`pest_enrsb.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_enrsb.f90#L25-L33) and owned by [Organic N Enrichment Ratio](../../nutrient-transport/organic-n-in-surface-runoff/enrichment-ratio.md). From source reading, [`pest_pesty.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_pesty.f90#L40-L44) checks the HRU organic-nitrogen enrichment override `hru(j)%hyd%erorgn` (`> 0.001`) instead of a separate pesticide enrichment input (`PSTENR` is absent in SWAT+):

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
| $\varepsilon_{\text{pst:sed}}$ | `er` (`hru(j)%hyd%erorgn` if `> 0.001`, else `enratio`) | [orgn\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgn_enrich.md) in `hydrology.hyd`, or [`pest_enrsb.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_enrsb.f90#L27-L33) |

### Changes from SWAT 2009

* Shares one daily CREAMS enrichment ratio calculation across organic nitrogen, phosphorus, pesticides, pathogens, and organic carbon rather than defining separate duplicate equations (TR-406 Eqs. 4:3.3.5–4:3.3.6 now cross-reference Eqs. 4:2.2.6–4:2.2.7).
* Removes the dedicated legacy pesticide enrichment input (`PSTENR`) summarized in Table 4:3-3 (active override behavior is documented under **Source Code Implementation**).

Table 4:3-3: SWAT+ input variables that pertain to sorbed pesticide loading.

| SWAT 2009 variable | SWAT+ field | Origin |
| --- | --- | --- |
| `SOL_BD` | `soil(j)%phys(1)%bd` | [bd](../../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` |
| `PSTENR` | Not implemented separately; `hru(j)%hyd%erorgn` read instead | [orgn\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgn_enrich.md) in `hydrology.hyd` |

### Related literature

* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A field scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:3.3.1, Eqs. 4:3.3.5–4:3.3.6, Table 4:3-3, pp. 286–287. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=311)
