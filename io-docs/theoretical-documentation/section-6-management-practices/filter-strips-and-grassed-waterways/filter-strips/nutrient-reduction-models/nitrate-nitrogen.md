# Nitrate Nitrogen

The vegetative filter strip model estimates nitrate retention in surface runoff from the reduction in runoff over each treated segment. The SWAT 2009 fit used 42 observations and excluded four Dillaha et al. (1989) observations in which the strip produced additional runoff. Sediment reduction was also statistically associated with nitrate retention in the data. The published regression uses runoff alone, consistent with nitrate being dissolved and with runoff and sediment reduction being correlated.

$$
NN_{R} = 39.4 + 0.584 R_{R} \qquad \text{6:5.1.6}
$$

where:

- $NN_{R}$ is the predicted reduction in nitrate nitrogen (%).
- $R_{R}$ is the runoff reduction (%) for the same strip segment.

The intercept gives a predicted nitrate reduction of 39.4% at zero net runoff reduction. Zero net reduction can occur if some incoming water infiltrates while rainfall over the strip generates new runoff. Dillaha et al. (1989) and Lee et al. (2000) reported nitrate retention at little or no net runoff reduction.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:5.1.6 Nitrate reduction | $NN_{R} = 39.4 + 0.584 R_{R}$ | **Direct**. Uses the published intercept of 39.4 and slope of 0.584 with each segment's runoff reduction. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L193-L199) |
| Segment nitrate bounds | Not an equation | **Code-only safeguard**. Caps both segment estimates to the range 0 to 100%. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L193-L199) |
| HRU weighting and nitrate load | Not an equation | **Direct**. Includes the bypass area in the denominator and scales the surface runoff nitrate load by the fraction remaining. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L201-L202) |
| Positive strip flag and runoff greater than 0.0001 mm | Not an equation | **Code-only safeguard**. Gates the daily calculation. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) |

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

The strip record, its geometry, and the flow fractions are mapped in [VFS SWAT+ Model Structure](../vfs-model-structure.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $NN_{R}$ (%) | `remove1`, `remove2` | Limited to 0–100%; combined as `surqno3_remove` |
| $R_{R}$ (%) | `surq_remove1`, `surq_remove2` | See [Empirical Model Development](../empirical-model-development.md) |

### Changes from SWAT 2009

SWAT+ retains the SWAT 2009 regression coefficients and applies the regression separately to the lightly loaded and concentrated segments. The daily filter uses lagged surface loads under the HRU filter strip flag. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L193-L202) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L601-L611)

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:5.1.3, Eq. 6:5.1.4 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- White MJ and Arnold JG. 2009. Development of a simplistic vegetative filter strip model for sediment and nutrient retention at the field scale. _Hydrol. Process._ 23, 1602-1616.
- Dillaha TA, Reneau RB, Mostaghimi S, Lee D. 1989. Vegetative filter strips for agricultural nonpoint source pollution control. _Transactions of the ASAE_ 32(2): 513-519.
- Lee KH, Isenhart TM, Schultz RC, Mickelson SK. 2000. Multispecies riparian buffers trap sediment and nutrients during rainfall simulations. _Journal of Environmental Quality_ 29(4): 1200-1205.
