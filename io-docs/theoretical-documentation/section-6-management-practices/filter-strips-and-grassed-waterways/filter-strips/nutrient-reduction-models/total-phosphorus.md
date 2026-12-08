# Total Phosphorus

Total phosphorus in runoff includes dissolved and particulate forms. Particulate phosphorus can dominate losses from conventionally cultivated fields, where eroded soil carries organic and mineral phosphorus. The SWAT 2009 fit used total phosphorus observations from 63 measurements and explained 43% of the variation using sediment reduction. The fitted intercept was statistically insignificant, so the equation is proportional to sediment reduction.

$$
TP_{R} = 0.90 S_{R} \qquad \text{6:5.1.5}
$$

where $TP_{R}$ is the fitted total phosphorus reduction (%) and $S_{R}$ is the sediment reduction (%) for the same strip segment.

The filter model uses this fit to estimate retention of the particulate phosphorus load. Dissolved phosphorus has a [separate runoff-based regression](soluble-phosphorus.md).

### Source Code Implementation

The hydrologic response unit (HRU) calls the filter after surface runoff, sediment, and nutrients have been lagged, if the filter strip flag is positive. The filter runs when surface runoff exceeds 0.0001 mm. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L601-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84)

The sediment reduction for each segment is estimated from its sediment loading and runoff reduction. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L105-L107) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L130)

The filter weights the two segment reductions by their contributing drainage areas and divides by the full HRU area. The channelized bypass area contributes zero removal. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) The weighted percentage scales the active mineral, stable mineral, and organic phosphorus loads carried with sediment. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L215-L218)

[smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L209)

```fortran
      remove1 = 0.903 * sed_remove1
      if (remove1 > 100.) remove1 = 100.
      if (remove1 < 0.) remove1 = 0.
```

[smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L211-L218)

```fortran
      remove2 = 0.903 * sed_remove2
      if (remove2 > 100.) remove2 = 100.
      if (remove2 < 0.) remove2 = 0.

      partP_remove = (remove1 * drain_vfs1 + remove2 * drain_vfs2)/hru(j)%area_ha
      sedminpa(j) = sedminpa(j) * (1. - partP_remove / 100.)
      sedminps(j) = sedminps(j) * (1. - partP_remove / 100.)
      sedorgp(j) = sedorgp(j) * (1. - partP_remove / 100.)
```

#### Input parameter mapping

| Input | How SWAT+ uses it |
| --- | --- |
| [vfs](../../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md) | Selects the filter strip record. [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L115-L122) |
| [flag](../../../../../introduction-1/structural-practices/filterstrip.str/flag.md) | A positive flag enables the filter strip. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) |
| [fld\_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md) | Field-to-strip area ratio. The strip area sets runoff depth and sediment loading over each segment. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L93-L107) |
| [con\_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md) | Fraction of the HRU draining toward the concentrated segment. Controls its contributing area and the weighting. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) |
| [cha\_q](../../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md) | Channelized fraction of concentrated flow. Its contributing area bypasses the filter. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) |
| [soil\_k](../../../../../introduction-1/soils/soils.sol/soil_k.md) | Top-layer saturated hydraulic conductivity drives the runoff reduction regression that feeds the sediment reduction predictor. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L130) |

#### Equation-to-code status at 43ce5456

| Equation or behavior | Status | Implementation |
| --- | --- | --- |
| 6:5.1.5, both segments | Modified | Uses a slope of 0.903 with no intercept for each segment's sediment reduction. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L213) |
| Segment particulate phosphorus bounds | Code-only safeguard | Caps both segment estimates to the range 0 to 100%. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L213) |
| HRU weighting and particulate phosphorus loads | Direct | Includes the bypass area in the denominator and applies the fraction remaining to all three particulate pools. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L215-L218) |
| Positive strip flag and runoff greater than 0.0001 mm | Code-only safeguard | Gates the daily calculation. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) |

### Changes from SWAT 2009

SWAT 2009 prints the slope as 0.90. SWAT+ uses 0.903 and, as in the manual, applies the relation to the particulate phosphorus pools. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L218)

### Related literature

- **Tier B (Secondary checked).** Neitsch et al. (2011) reproduces equation 6:5.1.5. [SWAT 2009 theory, p. 418](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=445)
- **Tier C (Inherited).** White and Arnold (2009) developed the filter strip regressions. [References](../../../../references.md)
- **Tier E (Code-only safeguard).** SWAT+ checks daily runoff and bounds the segment values used in the calculation. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L213)
