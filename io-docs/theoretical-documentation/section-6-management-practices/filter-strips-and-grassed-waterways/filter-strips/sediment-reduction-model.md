# Sediment Reduction Model

A vegetative filter strip slows runoff as it passes through vegetation and promotes infiltration into the soil. Both processes reduce the amount of sediment that runoff can carry, which promotes deposition. Sediment loading is the upslope sediment mass delivered per unit strip area.

$$
S_L = 0.1\,\frac{Y_{\mathrm{sed}}}{A_{\mathrm{HRU}}}\,D \qquad \text{6:5.1.3}
$$

where:

- $S_L$ is the sediment loading over the segment ($\text{kg/m}^2$).
- $Y_{\mathrm{sed}}$ is the daily sediment yield (metric tons).
- $A_{\mathrm{HRU}}$ is the HRU area (ha).
- $D$ is the drainage-to-strip area ratio of the segment (dimensionless).

The factor of 0.1 converts metric tons per hectare to kilograms per square meter. The sediment reduction is estimated from this loading and from the [runoff reduction](empirical-model-development.md), which represents the contribution of infiltration to sediment trapping.

$$
S_R = 79.0 - 1.04 S_L + 0.213 R_R \qquad \text{6:5.1.4}
$$

where:

- $S_R$ is predicted sediment reduction (%).
- $S_L$ is the sediment loading over the segment ($\text{kg/m}^2$).
- $R_R$ is the predicted runoff reduction (%).

The coefficients use the numerical values in these units.

The regression was fitted to 62 experiments. Sediment loading alone explained 41% of the observed variation, and including runoff reduction raised that share to 64%. The model evaluates the relationship separately for the lightly loaded and concentrated segments. Each estimate is limited to the range of 0 to 100%. The two estimates are combined as described in [VFS SWAT+ Model Structure](vfs-model-structure.md).

![Figure 6:5-2. Observed sediment reduction as a function of sediment loading.](../../../../.gitbook/assets/new2.jpg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:5.1.3 Segment sediment loading | $S_L = 0.1\,\frac{Y_{\mathrm{sed}}}{A_{\mathrm{HRU}}}\,D$ | **Direct**. Only the two treated drainage areas enter the weighted removal. The denominator includes the entire HRU. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L107) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L132-L135) |
| 6:5.1.4 Sediment reduction | $S_R = 79.0 - 1.04 S_L + 0.213 R_R$ | **Direct**. Same coefficients for both segments. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L130) |
| Runoff reduction as a predictor | Not an equation | **Direct**. The two bounded runoff estimates enter the respective sediment regressions. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L130) |
| Daily gate, 0–100% segment caps and nonnegative bulk yield | Not an equation | **Code-only safeguard**. Applies a positive flag and minimum runoff depth before evaluating the regressions. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L135) |
| Particle-class deduction | Not an equation | **Modified**. Sequential deduction uses the already reduced bulk yield. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L134-L174) |
| Zero area ratio with the strip enabled | Not an equation | **Modified**. Setup permits zero and the area calculations then divide by it. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L61) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L93-L103) |

After surface lagging, the HRU calls the filter when its flag is positive. Inside the filter, processing requires `surfq(j) > 0.0001` mm. The routine assigns 90% and 10% of strip area to the two segments. It scales the HRU runoff depth by each segment's drainage-to-strip area ratio. For sediment loading, it assigns each segment its drainage-area share of `sedyld` in metric tons, converts it to kilograms and divides by the corresponding strip area in square meters. That incoming bulk load can include lateral and tile sediment added before the filter call. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L598-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L107) [swr_latsed.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L37-L47)

The routine computes and bounds both runoff reductions, then uses them in the sediment regression. It bounds both sediment reductions to 0–100% and weights them by segment drainage area divided by total HRU area. The bypass area contributes zero removal. The estimated runoff reduction is used in constituent calculations. The filter leaves runoff depth unchanged. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L109-L135) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L190-L202) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L233-L248)

[`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L132) contains the regression and the area weighting:

```fortran
      sed_remove1 = 79.0 - 1.04 * vfs_sed1 + 0.213 * surq_remove1
      if (sed_remove1 > 100.) sed_remove1 = 100.
      if (sed_remove1 < 0.) sed_remove1 = 0.

      sed_remove2 = 79.0 - 1.04 * vfs_sed2 + 0.213 * surq_remove2
      if (sed_remove2 > 100.) sed_remove2 = 100.
      if (sed_remove2 < 0.) sed_remove2 = 0.

      sed_remove = (sed_remove1 * drain_vfs1 + sed_remove2 * drain_vfs2) / hru(j)%area_ha
```

The bulk sediment update and the start of the particle-class adjustment are shown in [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L134-L141).

```fortran
      sedyld(j) = sedyld(j) * (1. - sed_remove / 100.)
      sedyld(j) = Max(0., sedyld(j))

      sedtrap = sedyld(j) * sed_remove / 100.
      xrem = 0.

      if (sedtrap <= lagyld(j)) then
        lagyld(j) = lagyld(j) - sedtrap
```

**Suspected bug in the current SWAT+ source.** The particle-class deduction is calculated from the remaining bulk yield after it has been reduced. For example, with 10 t incoming and 40% removal, bulk yield falls by 4 t while the requested particle-class deduction is only 2.4 t. The deduction is taken from large aggregates first, then sand, small aggregates, silt and clay, with each class kept nonnegative. The hydrograph carries bulk sediment and the five classes as separate values. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L134-L174) [hru_hyds.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L66-L68) [hru_hyds.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L84-L88)

**Suspected bug in the current SWAT+ source.** An enabled strip can retain a zero field-to-strip area ratio. The segment areas divide by that ratio and the resulting segment runoff depths feed the logarithms. The runoff-depth threshold checks HRU runoff only. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L61) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L118)

The strip record, its geometry, and the flow fractions are mapped in [VFS SWAT+ Model Structure](vfs-model-structure.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $S_L$ ($\text{kg/m}^2$) | `vfs_sed1`, `vfs_sed2` | One value for each segment |
| $Y_{\mathrm{sed}}$ (metric tons) | `sedyld(j)` | Yield after surface lagging |
| $A_{\mathrm{HRU}}$ (ha) | `hru(j)%area_ha` | HRU area |
| $D$ | `vfs_ratio1`, `vfs_ratio2` | See [VFS SWAT+ Model Structure](vfs-model-structure.md) |
| $S_R$ (%) | `sed_remove1`, `sed_remove2` | Limited to 0–100% |
| $R_R$ (%) | `surq_remove1`, `surq_remove2` | See [Empirical Model Development](empirical-model-development.md) |

### Changes from SWAT 2009

SWAT+ retains the sediment regression and the two-segment treatment with a channelized bypass. Strip selection and its area and flow parameters are now assigned through the land-use and structural-practice records. SWAT 2009 described uniform loading over the field and specified the area and flow inputs at the HRU level.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:5.1.2, Eq. 6:5.1.2 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- White MJ and Arnold JG. 2009. Development of a simplistic vegetative filter strip model for sediment and nutrient retention at the field scale. _Hydrol. Process._ 23, 1602-1616.
- Barfield BJ, Blevins RL, Fogle AW, Madison CE, Inamdar S, Carey DI, Evangelou VP. 1998. Water quality impacts of natural filter strips in karst areas. _Transactions of the ASAE_ 41(2): 371-381.
- Dosskey MG, Helmers MJ, Eisenhauer DE, Franti TG, Hoagland KD. 2002. Assessment of concentrated flow through riparian buffers. _Journal of Soil and Water Conservation_ 57(6): 336-343.
