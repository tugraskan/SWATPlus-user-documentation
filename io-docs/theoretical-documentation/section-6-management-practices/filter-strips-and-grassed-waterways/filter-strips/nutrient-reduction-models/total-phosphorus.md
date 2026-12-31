# Total Phosphorus

Total phosphorus in runoff comprises both dissolved and particulate forms, with particulate phosphorus typically dominating losses from conventionally cultivated fields where eroded soil carries organic and mineral phosphorus. The empirical total phosphorus regression uses sediment reduction as its sole predictor (White and Arnold, 2009). Fitted to 63 literature observations—the largest dataset among the four nutrient regressions—sediment reduction explained 43 percent of observed variability ($R^2 = 0.43$; see Figure 6:5-3 in [Total Nitrogen](total-nitrogen.md)), and the intercept was not statistically significant, yielding a proportional relationship:

$$
TP_R = 0.90 S_R \qquad \text{6:5.1.5}
$$

where:

* $TP_R$ is the predicted total phosphorus reduction (%), and
* $S_R$ is the bounded segment sediment reduction (%; see Eq. 6:5.1.2 in [Sediment Reduction Model](../sediment-reduction-model.md)), evaluated on a 0–100 scale.

Although fitted to total phosphorus observations, the model applies Eq. 6:5.1.5 strictly to particulate phosphorus forms (organic, active mineral, and stable mineral phosphorus attached to sediment); dissolved [soluble phosphorus](soluble-phosphorus.md) uses a separate runoff-based regression. Eq. 6:5.1.5 is evaluated separately on the broad (90%) and concentrated (10%) segments, clipped to 0–100 percent, and combined using the [drainage-area weighting](README.md) with zero removal for channelized bypass.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Total phosphorus reduction $TP_R$ | 6:5.1.5 | Modified in [`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L213): uses unrounded slope `0.903` instead of the published `0.90` on both treated segments. |
| Drainage-area weighting and particulate P scaling | Direct | [`smp_filter.f90#L215-L218`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L215-L218) weights `remove1` and `remove2` by `drain_vfs1` and `drain_vfs2` over `hru(j)%area_ha` and scales `sedminpa(j)`, `sedminps(j)`, and `sedorgp(j)`. |
| Combined total phosphorus removal | Not implemented | [`smp_filter.f90#L207-L218`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L218) applies Eq. 6:5.1.5 only to particulate pools; dissolved `surqsolp(j)` uses its own regression. |
| Daily gate and 0–100% bounds | Code-only safeguard | Requires `vfsi > 0.` ([`hru_control.f90#L607-L611`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611)) and `surfq(j) > .0001` mm ([`smp_filter.f90#L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L84)); clamps both segment estimates to `[0., 100.]` (reaching at most `90.3%` for bounded `sed_remove`). |

#### Particulate phosphorus removal and weighting

After computing bounded segment sediment reductions (`sed_remove1`, `sed_remove2`) at [`smp_filter.f90#L124-L130`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L130), the routine evaluates the proportional relationship with slope `0.903`, weights the two treated segments over the full HRU area (bypassed drainage `drain_vfs3` gets zero removal), and scales all three sediment-bound phosphorus pools (kg P/ha):

[`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L207-L209)

```fortran
      remove1 = 0.903 * sed_remove1
      if (remove1 > 100.) remove1 = 100.
      if (remove1 < 0.) remove1 = 0.
```

[`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L211-L218)

```fortran
      remove2 = 0.903 * sed_remove2
      if (remove2 > 100.) remove2 = 100.
      if (remove2 < 0.) remove2 = 0.

      partP_remove = (remove1 * drain_vfs1 + remove2 * drain_vfs2)/hru(j)%area_ha
      sedminpa(j) = sedminpa(j) * (1. - partP_remove / 100.)
      sedminps(j) = sedminps(j) * (1. - partP_remove / 100.)
      sedorgp(j) = sedorgp(j) * (1. - partP_remove / 100.)
```

Incoming `sedorgp(j)` can include lateral-flow organic phosphorus added prior to surface lagging at [`swr_latsed.f90#L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L52) (whose `/10000.` divisor is recorded as a suspected scaling defect in [MODEL_ISSUES.md](../../../../../../MODEL_ISSUES.md)). After filtering, the three particulate pools are summed, converted to kilograms, and exported on the surface-runoff hydrograph at [`hru_hyds.f90#L69-L70`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L69-L70). Active strips with `vfsratio = 0.` divide by zero earlier at [`smp_filter.f90#L94-L95`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L94-L95) (also recorded in [MODEL_ISSUES.md](../../../../../../MODEL_ISSUES.md)).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Land-use strip pointer and flag | `vfs`, `vfsi` | Input ([vfs](../../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md), [flag](../../../../../introduction-1/structural-practices/filterstrip.str/flag.md)) |
| Field-to-strip area ratio | `vfsratio` (`0–300`) | Input ([fld_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md)) via [`structure_set_parms.f90#L58-L61`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L58-L61) |
| Concentrated and bypass fractions | `vfscon`, `vfsch` | Input ([con_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md), [cha_q](../../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md)) via [`structure_set_parms.f90#L63-L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L63-L68) |
| Top-layer saturated hydraulic conductivity | `soil(j)%phys(1)%k` (mm/h) | Input ([soil_k](../../../../../introduction-1/soils/soils.sol/soil_k.md)) via [`smp_filter.f90#L112-L116`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L116) |

### Changes from SWAT 2009

* SWAT+ uses a slope of 0.903 rather than the rounded 0.90 printed in SWAT 2009 Eq. 6:5.1.5 while continuing to apply the relation exclusively to the three particulate phosphorus pools.
* Filter-strip configuration parameters are assigned through named structural records referenced by land use rather than HRU-level inputs.

### Related literature

* Neitsch et al. (2011), Section 6:5.1.3.3 and Eq. 6:5.1.5, p. 418. Included in the [theory references](../../../../references.md). [SWAT 2009 Theoretical Documentation, p. 418](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=445).
* White and Arnold (2009) developed the vegetative filter strip regressions (included in the [theory references](../../../../references.md)).
