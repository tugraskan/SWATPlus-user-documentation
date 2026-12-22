# Soluble Phosphorus

The vegetative filter strip model estimates dissolved phosphorus retention from the reduction in runoff over each treated segment. The regression omits the same four Dillaha et al. (1989) observations as the [nitrate regression](nitrate-nitrogen.md), where the strip generated additional runoff. The SWAT 2009 manual reports that runoff reduction explained 27% of the variation in soluble phosphorus reduction.

$$
DP_{R} = 29.3 + 0.51 R_{R} \qquad \text{6:5.1.8}
$$

where:

- $DP_{R}$ is the predicted dissolved phosphorus reduction (%).
- $R_{R}$ is the runoff reduction (%) for the same strip segment.

The intercept predicts 29.3% retention at zero net runoff reduction. Field observations near zero runoff reduction varied widely and included both retention and net export, so the intercept describes the fitted relationship across experiments.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:5.1.8 Soluble phosphorus reduction | $DP_{R} = 29.3 + 0.51 R_{R}$ | **Modified**. The broad segment uses this regression. For the concentrated segment, the result is computed but not used (suspected bug). [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L222-L231) |
| Regression, lightly loaded segment | Not an equation | **Direct**. Uses the published intercept of 29.3 and slope of 0.51 with the segment's runoff reduction. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L222-L224) |
| Regression, concentrated segment | Not an equation | **Not implemented**. Evaluates the regression, but its result is unused in the soluble phosphorus load calculation. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L226-L231) |
| Segment bounds | Not an equation | **Code-only safeguard**. Bounds the first segment's regression and rechecks the carried-over particulate value for the second segment. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L222-L228) |
| HRU weighting and soluble phosphorus load | Not an equation | **Modified**. Applies the area-weighted combination of the first segment's soluble phosphorus estimate and the second segment's particulate phosphorus estimate. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L211-L213) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L230-L231) |
| Positive strip flag and runoff greater than 0.0001 mm | Not an equation | **Code-only safeguard**. Gates the daily calculation. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) |

The hydrologic response unit (HRU) calls the filter after surface runoff, sediment, and nutrients have been lagged, if the filter strip flag is positive. The filter runs when surface runoff exceeds 0.0001 mm. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L601-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84)

The lightly loaded segment uses its own bounded runoff reduction. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L118) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L222-L224)

The filter combines the segment percentages by drainage area and scales the soluble phosphorus load in surface runoff. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L230-L231)

**Suspected bug in the current SWAT+ source.** The concentrated segment evaluates the published soluble phosphorus regression and stores the result in `remove21`. The bounds and weighted average both use `remove2`, which still holds the bounded particulate phosphorus estimate from the immediately preceding calculation (owned in [Total Phosphorus](total-phosphorus.md)). The second soluble phosphorus estimate therefore never reaches the load calculation. The carryover is a suspected defect in the implementation of the runoff-based theory.

[smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L222-L224)

```fortran
      remove1 = 29.3 + 0.51 * surq_remove1
      if (remove1 > 100.) remove1 = 100.
      if (remove1 < 0.) remove1 = 0.
```

[smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L226-L231)

```fortran
      remove21 = 29.3 + 0.51 * surq_remove2
      if (remove2 > 100.) remove2 = 100.
      if (remove2 < 0.) remove2 = 0.

      solp_remove = (remove1 * drain_vfs1 + remove2 * drain_vfs2)/hru(j)%area_ha
      surqsolp(j) = surqsolp(j) * (1. - solp_remove / 100.)
```

The strip record, its geometry, and the flow fractions are mapped in [VFS SWAT+ Model Structure](../vfs-model-structure.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $DP_{R}$ (%) | `remove1`, `remove21` | `remove21` is not used in `solP_remove` |
| $R_{R}$ (%) | `surq_remove1`, `surq_remove2` | See [Empirical Model Development](../empirical-model-development.md) |

### Changes from SWAT 2009

SWAT 2009 describes a runoff-based soluble phosphorus regression for the treated segments. SWAT+ evaluates the same formula in both segments, but the suspected assignment defect makes the concentrated segment's applied reduction sediment-based. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L211-L213) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L222-L231)

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:5.1.3, Eq. 6:5.1.6 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- White MJ and Arnold JG. 2009. Development of a simplistic vegetative filter strip model for sediment and nutrient retention at the field scale. _Hydrol. Process._ 23, 1602-1616.
- Dillaha TA, Reneau RB, Mostaghimi S, Lee D. 1989. Vegetative filter strips for agricultural nonpoint source pollution control. _Transactions of the ASAE_ 32(2): 513-519.
