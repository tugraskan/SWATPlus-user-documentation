# Total Nitrogen

Nitrogen lost in runoff from agricultural fields travels both dissolved in water and attached to eroded sediment. Harmel et al. (2006) reported that roughly 75 percent of nitrogen lost from conventionally tilled fields occurs in particulate forms, whereas dissolved nitrogen (such as nitrate) dominates under no-till management. Because most vegetative filter strip experiments in the literature simulated higher-erosion conditions dominated by particulate transport, the total nitrogen regression uses sediment reduction as its sole predictor (White and Arnold, 2009).

Fitted to 44 reported literature observations ($R^2 = 0.75$), after excluding two trials from Magette et al. (1989) in which nitrogen export increased due to flushing of previously trapped fine particulates, the empirical relationship is:

$$
TN_R = 0.036 S_R^{1.69} \qquad \text{6:5.1.3}
$$

where:

* $TN_R$ is the predicted total nitrogen reduction (%), and
* $S_R$ is the bounded segment sediment reduction (%; see Eq. 6:5.1.2 in [Sediment Reduction Model](../sediment-reduction-model.md)), evaluated on a 0–100 scale.

Although this regression was fitted to total nitrogen (which includes both soluble and particulate forms), the model applies it solely to particulate organic nitrogen; dissolved [nitrate nitrogen](nitrate-nitrogen.md) uses a separate runoff-based regression. Eq. 6:5.1.3 is evaluated separately on the broad (90%) and concentrated (10%) filter-strip segments, clipped to 0–100 percent, and combined using the [drainage-area weighting](README.md) with zero removal for channelized bypass.

![Figure 6:5-3. Four-panel nutrient reduction plots for vegetative filter strips from literature data: Total Nitrogen vs. Sediment Reduction (y = 0.036x^1.69, R² = 0.75, n = 44), Total Phosphorus vs. Sediment Reduction (y = 0.90x, R² = 0.43, n = 63), Nitrate Nitrogen vs. Runoff Reduction (y = 0.58x + 39.4, R² = 0.67, n = 42), and Soluble Phosphorus vs. Runoff Reduction (y = 0.51x + 29.3, R² = 0.27, n = 42).](../../../../../.gitbook/assets/new3.jpg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Total nitrogen reduction $TN_R$ | 6:5.1.3 | Direct in [`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L185) using identical coefficients for both treated segments. |
| Drainage-area weighting and particulate N scaling | Direct | [`smp_filter.f90#L187-L188`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L187-L188) weights `remove1` and `remove2` by `drain_vfs1` and `drain_vfs2` over `hru(j)%area_ha` and scales `sedorgn(j)`. |
| Combined total nitrogen removal | Not implemented | [`smp_filter.f90#L179-L202`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L202) applies Eq. 6:5.1.3 only to `sedorgn(j)`; dissolved `surqno3(j)` uses its own regression. |
| Daily gate and 0–100% bounds | Code-only safeguard | Requires `vfsi > 0.` ([`hru_control.f90#L607-L611`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611)) and `surfq(j) > .0001` mm ([`smp_filter.f90#L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L84)); clamps both segment estimates to `[0., 100.]` (with bounded `sed_remove`, the power law reaches at most about 86.4%). |

#### Particulate organic nitrogen removal and weighting

After computing bounded segment sediment reductions (`sed_remove1`, `sed_remove2`) at [`smp_filter.f90#L124-L130`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L130), the routine evaluates Eq. 6:5.1.3 for each segment:

[`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L179-L185)

```fortran
      remove1 = 0.036 * sed_remove1 ** 1.69
      if (remove1 > 100.) remove1 = 100.
      if (remove1 < 0.) remove1 = 0.

      remove2 = 0.036 * sed_remove2 ** 1.69
      if (remove2 > 100.) remove2 = 100.
      if (remove2 < 0.) remove2 = 0.
```

The segment reductions are then area-weighted over the full HRU area (giving the channelized bypass fraction `drain_vfs3` zero removal) and applied to `sedorgn(j)` (kg N/ha):

[`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L187-L188)

```fortran
      orgn_remove = (remove1 * drain_vfs1 + remove2 * drain_vfs2)/hru(j)%area_ha
      sedorgn(j) = sedorgn(j) * (1. - orgn_remove / 100.)
```

The incoming `sedorgn(j)` can include lateral-flow organic nitrogen added prior to surface lagging in [`swr_latsed.f90#L49-L51`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L49-L51) (whose `/10000.` divisor is recorded as a suspected unit-scaling defect in [MODEL_ISSUES.md](../../../../../../MODEL_ISSUES.md)). After filtering, `sedorgn(j)` is converted to kilograms and placed on the surface-runoff hydrograph at [`hru_hyds.f90#L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L68). Active strips with `vfsratio = 0.` divide by zero earlier at [`smp_filter.f90#L94-L95`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L94-L95) (also recorded in [MODEL_ISSUES.md](../../../../../../MODEL_ISSUES.md)).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Land-use strip pointer and flag | `vfs`, `vfsi` | Input ([vfs](../../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md), [flag](../../../../../introduction-1/structural-practices/filterstrip.str/flag.md)) |
| Field-to-strip area ratio | `vfsratio` (`0–300`) | Input ([fld_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md)) via [`structure_set_parms.f90#L58-L61`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L58-L61) |
| Concentrated and bypass fractions | `vfscon`, `vfsch` | Input ([con_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md), [cha_q](../../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md)) via [`structure_set_parms.f90#L63-L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L63-L68) |
| Top-layer saturated hydraulic conductivity | `soil(j)%phys(1)%k` (mm/h) | Input ([soil_k](../../../../../introduction-1/soils/soils.sol/soil_k.md)) via [`smp_filter.f90#L112-L116`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L116) |

### Changes from SWAT 2009

* SWAT+ retains Eq. 6:5.1.3 and continues to apply it only to particulate organic nitrogen after evaluating both treated filter-strip segments with 0–100 percent clipping and area-weighted aggregation over the HRU.
* Filter-strip configuration parameters are assigned through named structural records referenced by land use rather than HRU-level management inputs.

### Related literature

* Neitsch et al. (2011), Section 6:5.1.3.1, Eq. 6:5.1.3, and Figure 6:5-3, pp. 416–417. Included in the [theory references](../../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 416–417](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=443).
* White and Arnold (2009), Harmel et al. (2006), and Magette et al. (1989) document the filter-strip model development, particulate nitrogen transport context, and excluded flushing trials (included in the [theory references](../../../../references.md)).
