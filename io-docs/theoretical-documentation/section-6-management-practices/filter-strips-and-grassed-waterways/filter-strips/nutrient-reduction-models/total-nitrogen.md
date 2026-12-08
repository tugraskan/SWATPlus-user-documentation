# Total Nitrogen

Nitrogen reaches a vegetative filter strip both dissolved in runoff and attached to sediment. The total nitrogen regression reflects experiments in which erosion and particulate nitrogen transport were important. The fit used 44 reported observations. Two trials from Magette et al. (1989) were excluded because nitrogen export increased, which the authors attributed to flushing of previously trapped fine particles.

$$
TN_R = 0.036 S_R^{1.69} \qquad \text{6:5.1.3}
$$

where $TN_R$ is predicted total nitrogen reduction (%) and $S_R$ is predicted [sediment reduction](../sediment-reduction-model.md) (%), entered on a 0–100 scale.

The fit is evaluated separately for each treated segment using its bounded sediment reduction. The [drainage-area weighting](README.md) combines the two predictions and gives the bypass fraction zero removal. The resulting percentage reduces the sediment-associated organic nitrogen load. Dissolved [nitrate nitrogen](nitrate-nitrogen.md) has its own runoff-based regression.

![Figure 6:5-3. Measured and fitted nutrient reductions in vegetative filter strips.](../../../../../.gitbook/assets/new3.jpg)

### Source Code Implementation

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

#### Input parameter mapping

| Input | How SWAT+ uses it |
| --- | --- |
| [vfs](../../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md) | Looks up the named strip record. The strip reader loads its fields in record order, and initialization copies the matched values to the HRU. [scen_read_filtstrip.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/scen_read_filtstrip.f90#L38-L46) [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L115-L122) [structure_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L22-L24) [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L55) |
| [flag](../../../../../introduction-1/structural-practices/filterstrip.str/flag.md) | A positive value enables the filter routine for the HRU. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) |
| [fld\_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md) | Field-to-strip area ratio. Setup sets nonpositive values to zero and caps the ratio at 300. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L53-L61) |
| [con\_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md) | Fraction draining toward the concentrated segment. Setup substitutes 0.5 for nonpositive values and bounds the result to 0.1–0.95. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L62-L65) |
| [cha\_q](../../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md) | Fraction of concentrated flow that bypasses treatment. Setup bounds it to 0–0.95. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L66-L68) |
| [soil\_k](../../../../../introduction-1/soils/soils.sol/soil_k.md) | The active top soil layer's saturated hydraulic conductivity enters the runoff reduction for each segment. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L109-L118) |

#### Equation-to-code status at 43ce5456

| Equation or behavior | Status | Implementation |
| --- | --- | --- |
| Total nitrogen fit, 6:5.1.3 | Direct | The original coefficient and exponent are evaluated for each segment's bounded sediment reduction. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L130) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L185) |
| Drainage-area weighting and organic nitrogen load scaling | Direct | Uses both treated drainage areas and total HRU area. The result scales the single organic nitrogen load. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L187-L188) |
| Applying 6:5.1.3 to dissolved nitrate or combined total nitrogen | Not implemented | Surface nitrate uses its own regression and the code applies no combined total N reduction factor. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L176-L202) |
| Runoff threshold and 0–100% organic nitrogen bounds | Code-only safeguard | Each organic nitrogen prediction is checked against both limits. With sediment reduction already bounded, the power law ranges from 0 to about 86.4%. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L130) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L185) |

### Changes from SWAT 2009

The fit and its application to particulate nitrogen are retained. SWAT+ assigns the strip configuration through the land-use record and uses the fitted percentage to scale the organic nitrogen field that feeds the surface hydrograph. [SWAT 2009 theory, pp. 416 and 419–421](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=443) [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L115-L122) [hru_hyds.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L67-L71)

### Related literature

- **Tier B (Secondary checked).** Neitsch et al. (2011) reproduces equation 6:5.1.3 and its particulate application. [SWAT 2009 theory, p. 416](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=443)
- **Tier C (Inherited).** White and Arnold (2009) developed the filter strip regressions. Harmel et al. (2006) provides context on particulate and dissolved nitrogen in agricultural runoff. Magette et al. (1989) supplied the trials omitted from the fit. [References](../../../../references.md)
- **Tier E (Code-only safeguard).** The daily runoff gate and explicit clamps on both organic nitrogen estimates are shown in the source. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L185)
