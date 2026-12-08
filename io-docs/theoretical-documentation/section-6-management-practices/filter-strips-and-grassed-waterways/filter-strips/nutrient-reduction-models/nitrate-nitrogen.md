# Nitrate Nitrogen

The vegetative filter strip model estimates nitrate retention in surface runoff from the reduction in runoff over each treated segment. The SWAT 2009 fit used 42 observations and excluded four Dillaha et al. (1989) observations in which the strip produced additional runoff. Sediment reduction was also statistically associated with nitrate retention in the data. The published regression uses runoff alone, consistent with nitrate being dissolved and with runoff and sediment reduction being correlated.

$$
NN_{R} = 39.4 + 0.584 R_{R} \qquad \text{6:5.1.4}
$$

where $NN_{R}$ is the predicted reduction in nitrate nitrogen (%) and $R_{R}$ is the runoff reduction (%) for the same strip segment.

The intercept gives a predicted nitrate reduction of 39.4% at zero net runoff reduction. Zero net reduction can occur if some incoming water infiltrates while rainfall over the strip generates new runoff. Dillaha et al. (1989) and Lee et al. (2000) reported nitrate retention at little or no net runoff reduction.

### Source Code Implementation

The hydrologic response unit (HRU) calls the filter after surface runoff, sediment, and nutrients have been lagged, if the filter strip flag is positive. The filter runs when surface runoff exceeds 0.0001 mm. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L601-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84)

Both segments use their own bounded runoff reduction to estimate nitrate removal. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L118)

The filter weights the two segment reductions by their contributing drainage areas and divides by the full HRU area. The channelized bypass area contributes zero removal. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) The resulting removal percentage scales the surface runoff nitrate load `surqno3(j)`. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L201-L202)

[smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L193-L202)

```fortran
      remove1 = 39.4 + 0.584 * surq_remove1
      if (remove1 > 100.) remove1 = 100.
      if (remove1 < 0.) remove1 = 0.

      remove2 = 39.4 + 0.584 * surq_remove2
      if (remove2 > 100.) remove2 = 100.
      if (remove2 < 0.) remove2 = 0.

      surqno3_remove = (remove1 * drain_vfs1 + remove2 * drain_vfs2)/hru(j)%area_ha
      surqno3(j) = surqno3(j) * (1. - surqno3_remove / 100.)
```

#### Input parameter mapping

| Input | How SWAT+ uses it |
| --- | --- |
| [vfs](../../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md) | Selects the filter strip record. [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L115-L122) |
| [flag](../../../../../introduction-1/structural-practices/filterstrip.str/flag.md) | A positive flag enables the filter strip. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) |
| [fld\_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md) | Field-to-strip area ratio. The strip area sets the runoff depth over each segment. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L93-L103) |
| [con\_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md) | Fraction of the HRU draining toward the concentrated segment. Controls its contributing area and the weighting. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) |
| [cha\_q](../../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md) | Channelized fraction of concentrated flow. Its contributing area bypasses the filter. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) |
| [soil\_k](../../../../../introduction-1/soils/soils.sol/soil_k.md) | Top-layer saturated hydraulic conductivity drives the runoff reduction regression for each segment. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L118) |

#### Equation-to-code status at 43ce5456

| Equation or behavior | Status | Implementation |
| --- | --- | --- |
| 6:5.1.4, both segments | Direct | Uses the published intercept of 39.4 and slope of 0.584 with each segment's runoff reduction. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L193-L199) |
| Segment nitrate bounds | Code-only safeguard | Caps both segment estimates to the range 0 to 100%. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L193-L199) |
| HRU weighting and nitrate load | Direct | Includes the bypass area in the denominator and scales the surface runoff nitrate load by the fraction remaining. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L201-L202) |
| Positive strip flag and runoff greater than 0.0001 mm | Code-only safeguard | Gates the daily calculation. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) |

### Changes from SWAT 2009

SWAT+ retains the SWAT 2009 regression coefficients and applies the regression separately to the lightly loaded and concentrated segments. The daily filter uses lagged surface loads under the HRU filter strip flag. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L193-L202) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L601-L611)

### Related literature

- **Tier B (Secondary checked).** Neitsch et al. (2011) reproduces equation 6:5.1.4. [SWAT 2009 theory, p. 418](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=445)
- **Tier C (Inherited).** White and Arnold (2009) developed the filter strip regressions. Dillaha et al. (1989) and Lee et al. (2000) supplied the field observations discussed above. [References](../../../../references.md)
- **Tier E (Code-only safeguard).** SWAT+ checks daily runoff and bounds the segment values used in the calculation. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L193-L199)
