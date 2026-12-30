# Empirical Model Development

Because process-based vegetative filter strip (VFS) simulation in VFSMOD (Muñoz-Carpena et al., 1999) requires iterative solutions unsuitable for long-term watershed-scale runs, SWAT uses an empirical regression derived from 1,650 paired UH and VFSMOD simulations (Muñoz-Carpena and Parsons, 2005; White and Arnold, 2009). The synthetic dataset represented 3-hour storms of 10–100 mm on a 100 m × 10 m cultivated field (curve number 85, cover factor 0.1) with downslope strip widths of 1–20 m (drainage-to-strip area ratios of 5–100), slopes of 2, 5, and 10 percent, and 11 soil textural classes.

For each treated strip segment, runoff loading equals daily surface runoff multiplied by that segment's drainage-area-to-strip-area ratio:

$$
R_{L,i} = Q_{\text{surf}} D_i
$$

where:

* $R_{L,i}$ is the runoff loading over treated segment $i$ (mm),
* $Q_{\text{surf}}$ is the daily surface runoff depth from the hydrologic response unit (HRU) (mm), and
* $D_i$ is the drainage-area-to-strip-area ratio for segment $i$ (dimensionless).

The empirical regression estimates percentage runoff reduction from runoff loading and saturated hydraulic conductivity:

$$
R_R = 75.8 - 10.8 \ln(R_L) + 25.9 \ln(K_{\text{sat}}) \qquad \text{6:5.1.1}
$$

where:

* $R_R$ is the predicted runoff reduction (%),
* $R_L$ is the segment runoff loading (mm; must be positive), and
* $K_{\text{sat}}$ is the topsoil saturated hydraulic conductivity (mm/h; must be positive).

Because the unbounded regression spans roughly −30 to 160 percent (coefficient of determination $R^2 = 0.76$), each segment prediction is clipped to 0–100 percent so filter strips neither generate runoff nor remove more than 100 percent ($R^2 = 0.84$ against VFSMOD after clipping; Figure 6:5-1):

$$
R_{R,i}^{\text{bound}} = \min\!\left(100,\, \max\!\left(0,\, R_{R,i}\right)\right)
$$

where:

* $R_{R,i}^{\text{bound}}$ is the bounded runoff reduction for segment $i$ (%), and
* $R_{R,i}$ is the unbounded regression prediction for segment $i$ (%).

The whole-field runoff reduction weights the two treated segments by their contributing field areas over total HRU area (so channelized bypass contributes zero removal):

$$
R_{R,\text{field}} = \frac{A_1 R_{R,1}^{\text{bound}} + A_2 R_{R,2}^{\text{bound}}}{A_{\text{HRU}}}
$$

where:

* $R_{R,\text{field}}$ is the whole-HRU runoff reduction estimate (%),
* $A_1$ and $A_2$ are the contributing drainage areas of the broad and heavily loaded segments (ha),
* $R_{R,1}^{\text{bound}}$ and $R_{R,2}^{\text{bound}}$ are the bounded removal percentages for those segments (%), and
* $A_{\text{HRU}}$ is the total HRU area (ha).

Segment predictions feed the sediment and dissolved-nutrient models, while the whole-field value drives dissolved pesticide retention; surface runoff depth itself continues into downstream routing.

![Figure 6:5-1. Comparison of the empirical runoff reduction regression against 1,650 VFSMOD simulations: unbounded above (y = 0.76x + 10.0, R² = 0.76, NSE = 0.76) and bounded to 0–100 percent below (y = 0.70x + 10.5, R² = 0.84, NSE = 0.81).](../../../../.gitbook/assets/new1.jpg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Segment runoff loading $R_{L,i}$ | Unnumbered | Direct in [`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L97-L103) (`vfs_ratio1 * surfq(j)` and `vfs_ratio2 * surfq(j)`). |
| Runoff reduction regression $R_R$ | 6:5.1.1 | Direct in [`smp_filter.f90#L112-L118`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L118), using top-layer `soil(j)%phys(1)%k`. |
| Bounds and whole-HRU weighting $R_{R,i}^{\text{bound}}, R_{R,\text{field}}$ | Unnumbered | Direct in [`smp_filter.f90#L113-L120`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L113-L120). |
| Runoff activation gate | Code-only safeguard | [`smp_filter.f90#L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L84) skips filtration when `surfq(j) <= 0.0001` mm. |
| Zero `vfsratio` and log-domain protection | Not implemented | [`structure_set_parms.f90#L51-L61`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L61) permits active `vfsratio = 0.`, causing division by zero before `Log(...)` (suspected defect). |
| Hydrograph water deduction | Not implemented | Runoff reduction alters constituent loads only; `surfq(j)` continues unmodified into HRU routing ([`hru_control.f90#L676-L689`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L676-L689)). |

#### Segment runoff evaluation

After surface-runoff lag ([`hru_control.f90#L601-L611`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L601-L611)), [`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L120) applies Eq. 6:5.1.1 independently to both segments, clips each to `[0., 100.]`, and computes the contributing-area-weighted HRU reduction:

[`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L120)

```fortran
      surq_remove1 = 75.8-10.8 * Log(vfs_depth1) + 25.9 * Log(soil(j)%phys(1)%k)
      if (surq_remove1 > 100.) surq_remove1 = 100.
      if (surq_remove1 < 0.) surq_remove1 = 0.

      surq_remove2 = 75.8-10.8 * Log(vfs_depth2) + 25.9 * Log(soil(j)%phys(1)%k)
      if (surq_remove2 > 100.) surq_remove2 = 100.
      if (surq_remove2 < 0.) surq_remove2 = 0.

      surq_remove = (surq_remove1 * drain_vfs1 + surq_remove2 * drain_vfs2)/hru(j)%area_ha
```

Top-layer saturated hydraulic conductivity uses hydrologic-soil-group defaults when nonpositive ([`soil_phys_init.f90#L62-L74`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L62-L74), [`soils_init.f90#L305-L312`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L305-L312)). Known `smp_filter` defects—including active `vfsratio = 0.`, section-2 soluble P variable mismatch, sediment size-class deduction order, and double pesticide deduction—are recorded in [MODEL_ISSUES.md](../../../../../MODEL_ISSUES.md).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Filter-strip active flag | `vfsi` | Input ([flag](../../../../introduction-1/structural-practices/filterstrip.str/flag.md)) |
| Whole-field area ratio $D$ | `vfsratio` | Input ([fld_vfs](../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md)) |
| Concentrated and bypass fractions | `vfscon`, `vfsch` | Input ([con_vfs](../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md), [cha_q](../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md)) |
| Saturated hydraulic conductivity $K_{\text{sat}}$ | `soil(j)%phys(1)%k` (mm/h) | Input ([soil_k](../../../../introduction-1/soils/soils.sol/soil_k.md)) |

### Changes from SWAT 2009

* SWAT+ carries over Eq. 6:5.1.1 with its original regression coefficients and 0–100 percent bounds.
* Filter-strip area and flow-partition parameters come from named structural records referenced by land use, and the regression is evaluated separately for each treated segment.

### Related literature

* Neitsch et al. (2011), Section 6:5.1.1, Eq. 6:5.1.1, and Figure 6:5-1, pp. 411–413. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 411–413](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=438).
* Chiang et al. (2012), *Int. J. Environ. Res. Public Health* 9(10):3654–3684, Eq. (1), p. 3660 ([doi:10.3390/ijerph9103654](https://doi.org/10.3390/ijerph9103654); [theory references](../../../references.md)).
* White and Arnold (2009), Muñoz-Carpena et al. (1999), and Muñoz-Carpena and Parsons (2005) document the regression development and VFSMOD/UH utilities (included in the [theory references](../../../references.md)).
