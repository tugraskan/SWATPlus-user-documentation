# Sediment Reduction Model

A vegetative filter strip slows runoff as it passes through vegetation and promotes infiltration into the soil. Both processes reduce the amount of sediment that runoff can carry, which promotes deposition. Sediment loading is the upslope sediment mass delivered per unit strip area. The runoff reduction term represents the contribution of infiltration to sediment trapping.

$$
S_R = 79.0 - 1.04 S_L + 0.213 R_R \qquad \text{6:5.1.2}
$$

where $S_R$ is predicted sediment reduction (%), $S_L$ is sediment loading ($\text{kg m}^{-2}$), and $R_R$ is predicted runoff reduction (%). The coefficients use the numerical values in these units.

The regression was fitted to 62 experiments. Sediment loading alone explained 41% of the observed variation, and including runoff reduction raised that share to 64%. The model evaluates the relationship separately for the lightly loaded and concentrated segments. It weights their reduction percentages by the fractions of field area draining to them. Fully channelized flow bypasses treatment.

![Figure 6:5-2. Observed sediment reduction as a function of sediment loading.](../../../../.gitbook/assets/new2.jpg)

### Source Code Implementation

After surface lagging, the HRU calls the filter when its flag is positive. Inside the filter, processing requires `surfq(j) > 0.0001` mm. The routine assigns 90% and 10% of strip area to the two segments. It scales the HRU runoff depth by each segment's drainage-to-strip area ratio. For sediment loading, it assigns each segment its drainage-area share of `sedyld` in metric tonnes, converts it to kilograms and divides by the corresponding strip area in square metres. That incoming bulk load can include lateral and tile sediment added before the filter call. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L598-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L107) [swr_latsed.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L37-L47)

The routine computes and bounds both runoff reductions, then uses them in equation 6:5.1.2. It bounds both sediment reductions to 0–100% and weights them by segment drainage area divided by total HRU area. The bypass area contributes zero removal. The estimated runoff reduction is used in constituent calculations. The filter leaves runoff depth unchanged. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L109-L135) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L190-L202) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L233-L248)

The bulk sediment update and the start of the particle-class adjustment are shown in [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L134-L141).

```fortran
      sedyld(j) = sedyld(j) * (1. - sed_remove / 100.)
      sedyld(j) = Max(0., sedyld(j))

      sedtrap = sedyld(j) * sed_remove / 100.
      xrem = 0.

      if (sedtrap <= lagyld(j)) then
        lagyld(j) = lagyld(j) - sedtrap
```

**Suspected bug in 43ce5456.** The particle-class deduction is calculated from the remaining bulk yield after it has been reduced. For example, with 10 t incoming and 40% removal, bulk yield falls by 4 t while the requested particle-class deduction is only 2.4 t. The deduction is taken from large aggregates first, then sand, small aggregates, silt and clay, with each class kept nonnegative. The hydrograph carries bulk sediment and the five classes as separate values. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L134-L174) [hru_hyds.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L66-L68) [hru_hyds.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L84-L88)

**Suspected bug in 43ce5456.** An enabled strip can retain a zero field-to-strip area ratio. The segment areas divide by that ratio and the resulting segment runoff depths feed the logarithms. The runoff-depth threshold checks HRU runoff only. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L61) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L118)

#### Input parameter mapping

| Input | How SWAT+ uses it |
| --- | --- |
| [vfs](../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md) | Looks up the named strip record. The strip reader loads its fields in record order, and initialization copies the matched values to the HRU. [scen_read_filtstrip.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/scen_read_filtstrip.f90#L38-L46) [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L115-L122) [structure_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L22-L24) [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L55) |
| [flag](../../../../introduction-1/structural-practices/filterstrip.str/flag.md) | A positive value enables the filter routine for the HRU. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) |
| [fld\_vfs](../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md) | Field-to-strip area ratio. Setup sets nonpositive values to zero and caps the ratio at 300. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L53-L61) |
| [con\_vfs](../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md) | Fraction draining toward the concentrated segment. Setup substitutes 0.5 for nonpositive values and bounds the result to 0.1–0.95. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L62-L65) |
| [cha\_q](../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md) | Fraction of concentrated flow that bypasses treatment. Setup bounds it to 0–0.95. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L66-L68) |
| [soil\_k](../../../../introduction-1/soils/soils.sol/soil_k.md) | The active top soil layer's saturated hydraulic conductivity enters the runoff reduction for each segment. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L109-L118) |

#### Equation-to-code status at 43ce5456

| Equation or behavior | Status | Implementation |
| --- | --- | --- |
| Sediment reduction, 6:5.1.2 | Direct | Same coefficients for both segments. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L130) |
| Segment loading, area weighting and bypass | Direct | Only the two treated drainage areas enter the weighted removal. The denominator includes the entire HRU. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L107) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L132-L135) |
| Runoff reduction as a predictor | Direct | The two bounded runoff estimates enter the respective sediment regressions. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L130) |
| Daily gate, 0–100% segment caps and nonnegative bulk yield | Code-only safeguard | Applies a positive flag and minimum runoff depth before evaluating the regressions. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L135) |
| Particle-class deduction | Modified | Sequential deduction uses the already reduced bulk yield. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L134-L174) |
| Zero area ratio with the strip enabled | Modified | Setup permits zero and the area calculations then divide by it. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L61) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L93-L103) |

### Changes from SWAT 2009

SWAT+ retains the sediment regression and the two-segment treatment with a channelized bypass. Strip selection and its area and flow parameters are now assigned through the land-use and structural-practice records. SWAT 2009 described uniform loading over the field and specified the area and flow inputs at the HRU level. [SWAT 2009 theory, pp. 414 and 419–421](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=441)

### Related literature

- **Tier B (Secondary checked).** Neitsch et al. (2011) reproduces the sediment regression in equation 6:5.1.2. [SWAT 2009 theory, p. 414](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=441)
- **Tier C (Inherited).** White and Arnold (2009) developed the field-scale filter strip model. Barfield et al. (1998) and Dosskey et al. (2002) provide background on trapping processes and concentrated flow. [References](../../../references.md)
- **Tier E (Code-only safeguard).** The minimum runoff threshold and nonnegative bulk sediment floor are implementation checks. The 0–100% runoff cap is also described in the historical theory. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L134-L135) [SWAT 2009 theory, pp. 412–413](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=439)
