# Total Nitrogen

Nitrogen reaches a vegetative filter strip both dissolved in runoff and attached to sediment. The total nitrogen regression reflects experiments in which erosion and particulate nitrogen transport were important. The fit used 44 reported observations. Two trials from Magette et al. (1989) were excluded because nitrogen export increased, which the authors attributed to flushing of previously trapped fine particles.

$$
TN_R = 0.036 S_R^{1.69} \qquad \text{6:5.1.5}
$$

where:

- $TN_R$ is predicted total nitrogen reduction (%).
- $S_R$ is predicted [sediment reduction](../sediment-reduction-model.md) (%), entered on a 0–100 scale.

The fit is evaluated separately for each treated segment using its bounded sediment reduction. The [drainage-area weighting](../vfs-model-structure.md) combines the two predictions and gives the bypass fraction zero removal. The resulting percentage reduces the sediment-associated organic nitrogen load. Dissolved [nitrate nitrogen](nitrate-nitrogen.md) has its own runoff-based regression.

![Figure 6:5-3. Measured and fitted nutrient reductions in vegetative filter strips.](../../../../../.gitbook/assets/new3.jpg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:5.1.5 Total nitrogen reduction | $TN_R = 0.036 S_R^{1.69}$ | **Direct**. The original coefficient and exponent are evaluated for each segment's bounded sediment reduction. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L130) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L185) |
| Drainage-area weighting and organic nitrogen load scaling | Not an equation | **Direct**. Uses both treated drainage areas and total HRU area. The result scales the single organic nitrogen load. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L187-L188) |
| Applying the total nitrogen fit to dissolved nitrate or combined total nitrogen | Not an equation | **Not implemented**. Surface nitrate uses its own regression and the code applies no combined total N reduction factor. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L176-L202) |
| Runoff threshold and 0–100% organic nitrogen bounds | Not an equation | **Code-only safeguard**. Each organic nitrogen prediction is checked against both limits. With sediment reduction already bounded, the power law ranges from 0 to about 86.4%. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L130) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L185) |

The daily HRU controller calls the filter after surface lagging when `vfsi` is positive, and the filter processes days with `surfq(j) > 0.0001` mm. It evaluates the power law using the two 0–100% sediment reductions before weighting them through the nitrogen regression. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L601-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L91) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L130)

[smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L185)

```fortran
      remove1 = 0.036 * sed_remove1 ** 1.69
      if (remove1 > 100.) remove1 = 100.
      if (remove1 < 0.) remove1 = 0.

      remove2 = 0.036 * sed_remove2 ** 1.69
      if (remove2 > 100.) remove2 = 100.
      if (remove2 < 0.) remove2 = 0.
```

The weighted organic nitrogen reduction divides by total HRU area, so the channelized drainage area lowers the overall percentage by contributing no removal. The resulting percentage scales `sedorgn` (kg N/ha). This is the organic nitrogen field carried into the surface hydrograph after conversion to kilograms. The load entering the filter can include lateral organic N added before surface lagging. Surface nitrate is adjusted separately and travels in its own hydrograph field. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L187-L202) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L598-L609) [swr_latsed.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L49-L52) [hru_hyds.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L67-L71)

[smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L187-L188)

```fortran
      orgn_remove = (remove1 * drain_vfs1 + remove2 * drain_vfs2)/hru(j)%area_ha
      sedorgn(j) = sedorgn(j) * (1. - orgn_remove / 100.)
```

The strip record, its geometry, and the flow fractions are mapped in [VFS SWAT+ Model Structure](../vfs-model-structure.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $TN_R$ (%) | `remove1`, `remove2` | Limited to 0–100%; combined as `orgn_remove` |
| $S_R$ (%) | `sed_remove1`, `sed_remove2` | See [Sediment Reduction Model](../sediment-reduction-model.md) |

### Changes from SWAT 2009

The fit and its application to particulate nitrogen are retained. SWAT+ assigns the strip configuration through the land-use record and uses the fitted percentage to scale the organic nitrogen field that feeds the surface hydrograph. [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L115-L122) [hru_hyds.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L67-L71)

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:5.1.3, Eq. 6:5.1.3 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- White MJ and Arnold JG. 2009. Development of a simplistic vegetative filter strip model for sediment and nutrient retention at the field scale. _Hydrol. Process._ 23, 1602-1616.
- Harmel D, Potter S, Ellis P, Reckhow K, Green C. 2006. Compilation of measured nutrient load data for agricultural land uses in the United States. _Journal of the American Water Resources Association_ 42(5): 1163-1178.
- Magette WL, Brinsfield RB, Palmer RE, Wood JD. 1989. Nutrient and sediment removal by vegetative filter strips. _Transactions of the ASAE_ 32(2): 663-667.
