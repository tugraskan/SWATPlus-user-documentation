# Soluble Phosphorus

The empirical soluble phosphorus regression predicts dissolved phosphorus retention in surface runoff from the runoff reduction over each treated filter-strip segment (White and Arnold, 2009). Developed from 42 observations—omitting the same four runoff-generating observations from Dillaha et al. (1989) censored in the [nitrate regression](nitrate-nitrogen.md)—this relationship is the weakest of the four nutrient models ($R^2 = 0.27$; see Figure 6:5-3 in [Total Nitrogen](total-nitrogen.md)), yet both its slope and intercept are statistically significant ($p = 0.01$):

$$
DP_R = 29.3 + 0.51 R_R \qquad \text{6:5.1.6}
$$

where:

* $DP_R$ is the predicted dissolved phosphorus reduction (%), and
* $R_R$ is the bounded segment runoff reduction (%; see Eq. 6:5.1.1 in [Empirical Model Development](../empirical-model-development.md)), evaluated on a 0–100 scale.

As with nitrate, the positive intercept predicts 29.3 percent retention even at zero net runoff reduction. Field measurements near zero runoff reduction are highly variable—Dillaha et al. (1989) observed soluble phosphorus reductions ranging from 43 percent to -31 percent under near-zero runoff reduction—so the intercept may reflect mechanisms similar to those proposed for nitrate (infiltration offset by strip-generated rainfall runoff or vegetation uptake) or experimental variability across studies. Eq. 6:5.1.6 is evaluated separately on the broad (90%) and concentrated (10%) segments and combined using the [drainage-area weighting](README.md) with zero removal for channelized bypass.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Soluble phosphorus reduction $DP_R$, segment 1 | 6:5.1.6 | Direct in [`smp_filter.f90#L222-L224`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L222-L224) using `29.3 + 0.51 * surq_remove1` (note the obsolete comment at `#L221`). |
| Soluble phosphorus reduction $DP_R$, segment 2 | 6:5.1.6 | Not implemented in effective load reduction (suspected defect): [`smp_filter.f90#L226-L228`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L226-L228) assigns Eq. 6:5.1.6 to unused `remove21` while clamping and using stale `remove2` from particulate P (`#L211-L213`). |
| Drainage-area weighting and soluble P scaling | Modified | [`smp_filter.f90#L230-L231`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L230-L231) weights segment-1 soluble P (`remove1`) with segment-2 particulate P (`remove2`) over `hru(j)%area_ha` and scales `surqsolp(j)`. |
| Daily gate and 0–100% bounds | Code-only safeguard | Requires `vfsi > 0.` ([`hru_control.f90#L607-L611`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611)) and `surfq(j) > .0001` mm ([`smp_filter.f90#L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L84)); clamps `remove1` (ranging from `29.3%` to `80.3%` for bounded `surq_remove1`) and re-clamps stale `remove2`. |

#### Segment soluble phosphorus removal and suspected carryover defect

After evaluating bounded runoff reductions (`surq_remove1`, `surq_remove2`) at [`smp_filter.f90#L112-L118`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L118), the routine computes soluble phosphorus removal on segment 1 and attempts the same on segment 2 before scaling `surqsolp(j)` (kg P/ha):

[`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L222-L224)

```fortran
      remove1 = 29.3 + 0.51 * surq_remove1
      if (remove1 > 100.) remove1 = 100.
      if (remove1 < 0.) remove1 = 0.
```

[`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L226-L231)

```fortran
      remove21 = 29.3 + 0.51 * surq_remove2
      if (remove2 > 100.) remove2 = 100.
      if (remove2 < 0.) remove2 = 0.

      solp_remove = (remove1 * drain_vfs1 + remove2 * drain_vfs2)/hru(j)%area_ha
      surqsolp(j) = surqsolp(j) * (1. - solp_remove / 100.)
```

Because line 226 assigns to `remove21` instead of `remove2`, the segment-2 soluble phosphorus estimate is never used; `remove2` still holds the bounded particulate phosphorus reduction (`0.903 * sed_remove2`) from [`smp_filter.f90#L211-L213`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L211-L213) (suspected defect recorded in [MODEL_ISSUES.md](../../../../../../MODEL_ISSUES.md)). Active strips with `vfsratio = 0.` also divide by zero earlier at [`smp_filter.f90#L94-L95`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L94-L95) (also in [MODEL_ISSUES.md](../../../../../../MODEL_ISSUES.md)). After filtering, `surqsolp(j)` is combined with tile labile phosphorus, converted to kilograms, and exported on the surface-runoff hydrograph at [`hru_hyds.f90#L72`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L72).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Land-use strip pointer and flag | `vfs`, `vfsi` | Input ([vfs](../../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md), [flag](../../../../../introduction-1/structural-practices/filterstrip.str/flag.md)) |
| Field-to-strip area ratio | `vfsratio` (`0–300`) | Input ([fld_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md)) via [`structure_set_parms.f90#L58-L61`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L58-L61) |
| Concentrated and bypass fractions | `vfscon`, `vfsch` | Input ([con_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md), [cha_q](../../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md)) via [`structure_set_parms.f90#L63-L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L63-L68) |
| Top-layer saturated hydraulic conductivity | `soil(j)%phys(1)%k` (mm/h) | Input ([soil_k](../../../../../introduction-1/soils/soils.sol/soil_k.md)) via [`smp_filter.f90#L112-L116`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L116) |

### Changes from SWAT 2009

* SWAT+ evaluates the same Eq. 6:5.1.6 regression coefficients (`29.3` and `0.51`) on both treated segments with 0–100 percent clipping and area-weighted aggregation over the full HRU, and retains them on `surqsolp(j)` after surface lagging.
* Filter-strip configuration parameters are assigned through named structural records referenced by land use rather than HRU-level inputs.

### Related literature

* Neitsch et al. (2011), Section 6:5.1.3.4 and Eq. 6:5.1.6, p. 419. Included in the [theory references](../../../../references.md). [SWAT 2009 Theoretical Documentation, p. 419](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=446).
* White and Arnold (2009) and Dillaha et al. (1989) document the filter-strip regressions and low-runoff soluble phosphorus field measurements (included in the [theory references](../../../../references.md)).
