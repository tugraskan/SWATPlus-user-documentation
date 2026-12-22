# Total Phosphorus

Total phosphorus in runoff includes dissolved and particulate forms. Particulate phosphorus can dominate losses from conventionally cultivated fields, where eroded soil carries organic and mineral phosphorus. The SWAT 2009 fit used total phosphorus observations from 63 measurements and explained 43% of the variation using sediment reduction. The fitted intercept was statistically insignificant, so the equation is proportional to sediment reduction.

$$
TP_{R} = 0.903 S_{R} \qquad \text{6:5.1.7}
$$

where:

- $TP_{R}$ is the fitted total phosphorus reduction (%).
- $S_{R}$ is the sediment reduction (%) for the same strip segment.

The filter model uses this fit to estimate retention of the particulate phosphorus load. Dissolved phosphorus has a [separate runoff-based regression](soluble-phosphorus.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:5.1.7 Particulate phosphorus reduction | $TP_{R} = 0.903 S_{R}$ | **Direct**. Uses a slope of 0.903 with no intercept for the sediment reduction of each segment. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L213) |
| Regression, both segments | Not an equation | **Modified**. Uses a slope of 0.903 with no intercept for each segment's sediment reduction. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L213) |
| Segment particulate phosphorus bounds | Not an equation | **Code-only safeguard**. Caps both segment estimates to the range 0 to 100%. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L213) |
| HRU weighting and particulate phosphorus loads | Not an equation | **Direct**. Includes the bypass area in the denominator and applies the fraction remaining to all three particulate pools. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L215-L218) |
| Positive strip flag and runoff greater than 0.0001 mm | Not an equation | **Code-only safeguard**. Gates the daily calculation. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) |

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

The strip record, its geometry, and the flow fractions are mapped in [VFS SWAT+ Model Structure](../vfs-model-structure.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $TP_{R}$ (%) | `remove1`, `remove2` | Limited to 0–100%; combined as `partP_remove` |
| $S_{R}$ (%) | `sed_remove1`, `sed_remove2` | See [Sediment Reduction Model](../sediment-reduction-model.md) |

### Changes from SWAT 2009

SWAT 2009 prints the slope as 0.90. SWAT+ uses 0.903 and, as in the manual, applies the relation to the particulate phosphorus pools. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L218)

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:5.1.3, Eq. 6:5.1.5 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- White MJ and Arnold JG. 2009. Development of a simplistic vegetative filter strip model for sediment and nutrient retention at the field scale. _Hydrol. Process._ 23, 1602-1616.
