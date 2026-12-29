# Enrichment Ratio

As surface runoff flows over the soil surface, water energy preferentially detaches and transports fine clay particles that carry a disproportionate share of sorbed phosphorus. Consequently, eroded sediment has a higher phosphorus concentration than the bulk surface soil layer.

The phosphorus enrichment ratio, $\varepsilon_{\text{P:sed}}$, is defined as the ratio of the concentration of phosphorus transported with eroded sediment to the concentration of phosphorus in the top soil layer. By default, SWAT+ uses the shared daily storm-event CREAMS enrichment ratio calculated from runoff sediment concentration (Menzel, 1980), documented in Equations 4:2.2.6–4:2.2.7 on [Organic N Enrichment Ratio](../organic-n-in-surface-runoff/enrichment-ratio.md). When a user supplies a constant phosphorus enrichment ratio greater than $0.001$ for an HRU, that user-defined value replaces the calculated daily ratio for all storms in the simulation.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| CREAMS enrichment ratio and runoff sediment concentration | — | Cross-referenced process (owned in [Organic N Enrichment Ratio](../organic-n-in-surface-runoff/enrichment-ratio.md), Eqs. 4:2.2.6–4:2.2.7). Evaluates shared `enratio` (capped at `3.0`) in `pest_enrsb`. |
| Phosphorus enrichment override | — | Direct ([`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L66-L70)). Replaces `enratio` with `hru(j)%hyd%erorgp` whenever `erorgp > 0.001`. |

The daily CREAMS enrichment ratio `enratio` is computed once per storm event in [`pest_enrsb.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_enrsb.f90#L25-L33) and owned by [Organic N Enrichment Ratio](../organic-n-in-surface-runoff/enrichment-ratio.md). Inside [`nut_psed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_psed.f90#L66-L70), SWAT+ selects either the user override `hru(j)%hyd%erorgp` ([orgp\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgp_enrich.md) in `hydrology.hyd`) or the shared `enratio`:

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
| $\varepsilon_{\text{P:sed}}$ | `er` (`hru(j)%hyd%erorgp` if `> 0.001`, else `enratio`) | [orgp\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgp_enrich.md) in `hydrology.hyd`, or [`pest_enrsb.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_enrsb.f90#L27-L33) |

### Changes from SWAT 2009

* Shares one daily CREAMS enrichment ratio calculation across organic nitrogen, phosphorus, pesticides, pathogens, and organic carbon rather than defining separate duplicate equations (TR-406 Eqs. 4:2.4.3–4:2.4.4 now cross-reference Eqs. 4:2.2.6–4:2.2.7).
* Moves the phosphorus enrichment ratio override and soil bulk density inputs into the SWAT+ files summarized in Table 4:2-4.

Table 4:2-4: SWAT+ input variables that pertain to loading of P attached to sediment.

| SWAT 2009 variable | SWAT+ field | Origin |
| --- | --- | --- |
| `SOL_BD` | `soil(j)%phys(1)%bd` | [bd](../../../../introduction-1/soils/soils.sol/bd.md) in `soils.sol` |
| `ERORGP` | `hru(j)%hyd%erorgp` | [orgp\_enrich](../../../../introduction-1/hydrology/hydrology.hyd/orgp_enrich.md) in `hydrology.hyd` |

### Related literature

* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A field scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:2.4.1, Eqs. 4:2.4.3–4:2.4.4, Table 4:2-4, pp. 274–275. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=299)
