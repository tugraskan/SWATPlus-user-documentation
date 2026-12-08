# Soluble Phosphorus

The vegetative filter strip model estimates dissolved phosphorus retention from the reduction in runoff over each treated segment. The regression omits the same four Dillaha et al. (1989) observations as the [nitrate regression](nitrate-nitrogen.md), where the strip generated additional runoff. The SWAT 2009 manual reports that runoff reduction explained 27% of the variation in soluble phosphorus reduction.

$$
DP_{R} = 29.3 + 0.51 R_{R} \qquad \text{6:5.1.6}
$$

where $DP_{R}$ is the predicted dissolved phosphorus reduction (%) and $R_{R}$ is the runoff reduction (%) for the same strip segment.

The intercept predicts 29.3% retention at zero net runoff reduction. Field observations near zero runoff reduction varied widely and included both retention and net export, so the intercept describes the fitted relationship across experiments.

### Source Code Implementation

The hydrologic response unit (HRU) calls the filter after surface runoff, sediment, and nutrients have been lagged, if the filter strip flag is positive. The filter runs when surface runoff exceeds 0.0001 mm. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L601-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84)

The lightly loaded segment uses its own bounded runoff reduction. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L118) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L222-L224)

The filter combines the segment percentages by drainage area and scales the soluble phosphorus load in surface runoff. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L230-L231)

**Suspected bug in 43ce5456.** The concentrated segment evaluates the published soluble phosphorus regression and stores the result in `remove21`. The bounds and weighted average both use `remove2`, which still holds the bounded particulate phosphorus estimate from the immediately preceding calculation. The second soluble phosphorus estimate therefore never reaches the load calculation. The carryover is a suspected defect in the implementation of the runoff-based theory. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L211-L215) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L226-L231)

[smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L211-L213)

```fortran
      remove2 = 0.903 * sed_remove2
      if (remove2 > 100.) remove2 = 100.
      if (remove2 < 0.) remove2 = 0.
```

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

#### Input parameter mapping

| Input | How SWAT+ uses it |
| --- | --- |
| [vfs](../../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md) | Selects the filter strip record. [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L115-L122) |
| [flag](../../../../../introduction-1/structural-practices/filterstrip.str/flag.md) | A positive flag enables the filter strip. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) |
| [fld\_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md) | Field-to-strip area ratio. The strip area sets the runoff depth and sediment loading over each segment. The carried-over particulate estimate makes sediment loading relevant to the concentrated segment's applied soluble phosphorus removal. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L93-L107) |
| [con\_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md) | Fraction of the HRU draining toward the concentrated segment. Controls its contributing area and the weighting. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) |
| [cha\_q](../../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md) | Channelized fraction of concentrated flow. Its contributing area bypasses the filter. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) |
| [soil\_k](../../../../../introduction-1/soils/soils.sol/soil_k.md) | Top-layer saturated hydraulic conductivity drives both segment runoff regressions. The concentrated segment's runoff reduction also feeds the sediment reduction used in its carried-over particulate estimate. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L130) |

#### Equation-to-code status at 43ce5456

| Equation or behavior | Status | Implementation |
| --- | --- | --- |
| 6:5.1.6, lightly loaded segment | Direct | Uses the published intercept of 29.3 and slope of 0.51 with the segment's runoff reduction. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L222-L224) |
| 6:5.1.6, concentrated segment | Not implemented | Evaluates the regression, but its result is unused in the soluble phosphorus load calculation. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L226-L231) |
| Segment bounds | Code-only safeguard | Bounds the first segment's regression and rechecks the carried-over particulate value for the second segment. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L222-L228) |
| HRU weighting and soluble phosphorus load | Modified | Applies the area-weighted combination of the first segment's soluble phosphorus estimate and the second segment's particulate phosphorus estimate. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L211-L213) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L230-L231) |
| Positive strip flag and runoff greater than 0.0001 mm | Code-only safeguard | Gates the daily calculation. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) |

### Changes from SWAT 2009

SWAT 2009 describes a runoff-based soluble phosphorus regression for the treated segments. SWAT+ evaluates the same formula in both segments, but the suspected assignment defect makes the concentrated segment's applied reduction sediment-based. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L211-L213) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L222-L231)

### Related literature

- **Tier B (Secondary checked).** Neitsch et al. (2011) reproduces equation 6:5.1.6. [SWAT 2009 theory, p. 419](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=446)
- **Tier C (Inherited).** White and Arnold (2009) developed the filter strip regressions. Dillaha et al. (1989) provided the low-runoff measurements discussed in the manual. [References](../../../../references.md)
- **Tier E (Code-only safeguard).** SWAT+ checks daily runoff and bounds the segment values used in the calculation. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L222-L228)
