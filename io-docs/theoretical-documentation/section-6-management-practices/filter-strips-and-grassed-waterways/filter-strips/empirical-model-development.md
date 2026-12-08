# Empirical Model Development

The runoff reduction regression was fitted to 1,650 simulations from the Vegetative Filter Strip Model (VFSMOD) and its companion unit-hydrograph utility. The simulations represented three-hour storms of 10–100 mm, slopes of 2%, 5%, and 10%, and 11 soil textural classes. Ratios of upslope drainage area to strip area ranged from 5 to 100. The fitted relationship estimates infiltration-related retention from runoff loading and saturated hydraulic conductivity.

The runoff loading on a strip segment is the HRU runoff depth redistributed over the segment's area.

$$
R_{L,i} = Q_{\mathrm{surf}}D_i
$$

where $R_{L,i}$ is runoff loading over segment $i$ (mm), $Q_{\mathrm{surf}}$ is daily surface runoff depth over the HRU (mm), $D_i$ is the segment drainage-to-strip area ratio (dimensionless), and $i$ identifies the broad or heavily loaded segment (dimensionless index).

For each segment, the fitted regression estimates the percentage of runoff retained.

$$
R_R = 75.8 - 10.8\ln(R_L) + 25.9\ln(K_{\mathrm{sat}}) \qquad \text{6:5.1.1}
$$

where $R_R$ is the predicted runoff reduction (%), $R_L$ is the segment runoff loading (mm), and $K_{\mathrm{sat}}$ is the saturated hydraulic conductivity (mm/h). The natural logarithms use the numerical values in those units and require positive inputs. Retention decreases with increasing loading and increases with increasing conductivity.

The regression can yield values below zero or above 100%. The bounded estimate is

$$
R_{R,i}^{\mathrm{bound}} = \min\!\left(100,\max\!\left(0,R_{R,i}\right)\right)
$$

where $R_{R,i}^{\mathrm{bound}}$ is the bounded runoff reduction (%) for segment $i$ (dimensionless index) and $R_{R,i}$ is that segment's unbounded regression estimate (%).

A whole-field estimate weights the two segment reductions by their contributing drainage areas. The denominator includes the whole HRU, including the share that bypasses filtration.

$$
R_{R,\mathrm{field}} = \frac{A_1 R_{R,1}^{\mathrm{bound}} + A_2 R_{R,2}^{\mathrm{bound}}}{A_{\mathrm{HRU}}}
$$

where:

- $R_{R,\mathrm{field}}$ is the whole-HRU runoff reduction estimate (%).
- $A_1$ and $A_2$ are the contributing drainage areas of the treated broad and heavily loaded segments, respectively (ha).
- $R_{R,1}^{\mathrm{bound}}$ and $R_{R,2}^{\mathrm{bound}}$ are the bounded removal percentages for those segments (%).
- $A_{\mathrm{HRU}}$ is the whole HRU area (ha).

The segment estimates feed the sediment and dissolved-nutrient relationships. The whole-field estimate is used for dissolved pesticide retention. Both are pollutant-removal calculations, and the modeled runoff depth continues into surface routing.

![Figure 6:5-1. Comparison of the runoff regression with the VFSMOD simulations before bounding (top) and after bounding to 0–100% (bottom).](../../../../.gitbook/assets/new1.jpg)

### Source Code Implementation

#### Input parameter mapping

| Input | How SWAT+ uses it |
| --- | --- |
| [flag](../../../../introduction-1/structural-practices/filterstrip.str/flag.md) in filterstrip.str | Enables the daily strip call when the copied `vfsi` is positive. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L55) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611) |
| [fld_vfs](../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md) in filterstrip.str | Supplies `vfsratio`, used to compute both strip areas. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L61) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L93-L99) |
| [con_vfs](../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md) and [cha_q](../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md) in filterstrip.str | Supply the concentrated-flow and bypass fractions, `vfscon` and `vfsch`, that determine the contributing areas. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L54-L68) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L91) |
| [soil_k](../../../../introduction-1/soils/soils.sol/soil_k.md) in soils.sol | Supplies saturated hydraulic conductivity (mm/h). The calculation uses the top HRU layer, `soil(j)%phys(1)%k`. Nonpositive input values receive hydrologic-group defaults during soil initialization. [soil_phys_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L55-L74) [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L305-L312) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L118) |

HRU surface runoff is shared model state. The routine uses `surfq(j)` and both calculated area ratios after the HRU controller's lagging calls. The two segment estimates use the same top-layer conductivity and are bounded separately before aggregation. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L601-L611) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L103)

[smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L120)

```fortran
      surq_remove1 = 75.8-10.8 * Log(vfs_depth1) + 25.9 * Log(soil(j)%phys(1)%k)
      if (surq_remove1 > 100.) surq_remove1 = 100.
      if (surq_remove1 < 0.) surq_remove1 = 0.

      surq_remove2 = 75.8-10.8 * Log(vfs_depth2) + 25.9 * Log(soil(j)%phys(1)%k)
      if (surq_remove2 > 100.) surq_remove2 = 100.
      if (surq_remove2 < 0.) surq_remove2 = 0.

      surq_remove = (surq_remove1 * drain_vfs1 + surq_remove2 * drain_vfs2)/hru(j)%area_ha
```

#### Equation-to-code status

| Equation or behavior | Status | Implementation at 43ce5456 |
| --- | --- | --- |
| Segment loading | Direct | Both ratios multiply the same HRU runoff depth to give `vfs_depth1` and `vfs_depth2`. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L97-L103) |
| 6:5.1.1, segment runoff reduction | Direct | Both segments use the original coefficients and the natural logarithm of the top-layer conductivity in mm/h. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L118) |
| Segment bounds and whole-HRU weighting | Direct | The code clips each regression output to 0–100% as described in SWAT 2009 and weights the results by treated contributing areas. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L120) |
| Runoff threshold | Code-only safeguard | A day with runoff of 0.0001 mm or less skips filtration. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) |
| Zero area ratio and log domain | Modified | Suspected bug. An active record can retain a zero area ratio. It then divides by zero in the strip-area calculation before evaluating the logarithms, which have no separate positive-loading guard. The output bounds are applied after evaluating the regression. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L61) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L118) |
| Use in pollutant calculations | Direct | Segment estimates feed sediment and dissolved nutrient removals. The whole-HRU estimate contributes to dissolved pesticide removal. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L132) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L193-L202) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L220-L246) |
| Segment-2 soluble phosphorus and pesticide export | Modified | The segment-2 soluble-P estimate is calculated and discarded, and pesticide exports are reduced twice. See [Filter Strips](README.md) for both suspected bugs. |
| Deduction of estimated retained water from routed runoff | Not implemented | The water depth is used to compute loading. The retained fraction affects exported constituents and the HRU controller continues to route surface runoff. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L101-L120) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L676-L689) |

### Changes from SWAT 2009

The regression is carried over with its original coefficients and 0–100% bounds. The SWAT 2009 report prints the conductivity term as a separate positive contribution to equation 6:5.1.1. The strip area inputs now come from a named structural record, and the HRU controller applies the same regression to the loading in each segment. [Neitsch et al. (2011), SWAT 2009 theoretical documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=439) [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L68) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L101-L120)

### Related literature

- **Tier A (Primary checked)** — [Neitsch et al. (2011), SWAT 2009 theoretical documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=439), printed pp. 411–413, gives the simulation setup, equation 6:5.1.1, the 0–100% bounds, and Figure 6:5-1. Listed in the [theory bibliography](../../../references.md).
- **Tier B (Secondary checked)** — [Chiang et al. (2012), p. 3660, equation (1)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3506419/) reproduces the runoff regression. Absent from the [theory bibliography](../../../references.md).
- **Tier C (Inherited)** — [White and Arnold (2009)](https://doi.org/10.1002/hyp.7291) developed the regression from simulations using the process-based model of Muñoz-Carpena et al. (1999) and the utilities described by Muñoz-Carpena and Parsons (2005). All three are listed in the [theory bibliography](../../../references.md).
- **Tier E (Code-only safeguard)** — The 0.0001 mm threshold is an implementation constant. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84)
