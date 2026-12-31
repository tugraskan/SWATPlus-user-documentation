# Nitrate Nitrogen

The empirical nitrate nitrogen regression predicts retention in surface runoff from the runoff reduction over each treated filter-strip segment (White and Arnold, 2009). Fitted to 42 literature observations ($R^2 = 0.67$; see Figure 6:5-3 in [Total Nitrogen](total-nitrogen.md), where the plotted slope is rounded to 0.58), the analysis excluded four observations from Dillaha et al. (1989) with negative runoff reductions caused by additional runoff generated within the strip, because the filter-strip model does not generate additional loads. Although both runoff and sediment reductions were statistically significant predictors ($\alpha = 0.05$) when tested together—likely reflecting cross-correlation between runoff and sediment reduction (see Eq. 6:5.1.2 in [Sediment Reduction Model](../sediment-reduction-model.md))—the published regression uses runoff reduction alone, consistent with nitrate traveling in dissolved form:

$$
NN_R = 39.4 + 0.584 R_R \qquad \text{6:5.1.4}
$$

where:

* $NN_R$ is the predicted nitrate nitrogen reduction (%), and
* $R_R$ is the bounded segment runoff reduction (%; see Eq. 6:5.1.1 in [Empirical Model Development](../empirical-model-development.md)), evaluated on a 0–100 scale.

Both the slope and intercept are statistically significant ($p < 0.01$), implying a 39.4 percent nitrate reduction even at zero net runoff reduction. Field studies support this behavior: Dillaha et al. (1989) observed nitrate reductions of 52 percent and 32 percent with only 0 percent and 7 percent net runoff reductions, and Lee et al. (2000) measured a 61 percent nitrate reduction with 7 percent runoff reduction. Possible mechanisms include infiltration of incoming nitrate-bearing runoff offset by rainfall-generated runoff inside the strip, as well as foliar uptake by strip vegetation. Eq. 6:5.1.4 is evaluated separately on the broad (90%) and concentrated (10%) segments and combined using the [drainage-area weighting](README.md) with zero removal for channelized bypass.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Nitrate nitrogen reduction $NN_R$ | 6:5.1.4 | Direct in [`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L193-L199) using identical coefficients for both treated segments. |
| Drainage-area weighting and surface nitrate scaling | Direct | [`smp_filter.f90#L201-L202`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L201-L202) weights `remove1` and `remove2` by `drain_vfs1` and `drain_vfs2` over `hru(j)%area_ha` and scales `surqno3(j)`. |
| Daily gate and 0–100% bounds | Code-only safeguard | Requires `vfsi > 0.` ([`hru_control.f90#L607-L611`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611)) and `surfq(j) > .0001` mm ([`smp_filter.f90#L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L84)); clamps both segment estimates to `[0., 100.]` (with bounded `surq_remove`, Eq. 6:5.1.4 ranges from 39.4% to 97.8%). |

#### Segment nitrate removal and weighting

After computing bounded segment runoff reductions (`surq_remove1`, `surq_remove2`) at [`smp_filter.f90#L112-L118`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L118), the routine evaluates Eq. 6:5.1.4 on each segment, weights the two treated segments by their drainage areas over the full HRU area (so `drain_vfs3` contributes zero removal), and scales `surqno3(j)` (kg N/ha):

[`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L193-L202)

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

The adjusted `surqno3(j)` is converted to kilograms and written to the surface-runoff hydrograph at [`hru_hyds.f90#L71`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L71). Active strips with `vfsratio = 0.` divide by zero earlier at [`smp_filter.f90#L94-L95`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L94-L95) (recorded in [MODEL_ISSUES.md](../../../../../../MODEL_ISSUES.md)).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Land-use strip pointer and flag | `vfs`, `vfsi` | Input ([vfs](../../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md), [flag](../../../../../introduction-1/structural-practices/filterstrip.str/flag.md)) |
| Field-to-strip area ratio | `vfsratio` (`0–300`) | Input ([fld_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md)) via [`structure_set_parms.f90#L58-L61`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L58-L61) |
| Concentrated and bypass fractions | `vfscon`, `vfsch` | Input ([con_vfs](../../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md), [cha_q](../../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md)) via [`structure_set_parms.f90#L63-L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L63-L68) |
| Top-layer saturated hydraulic conductivity | `soil(j)%phys(1)%k` (mm/h) | Input ([soil_k](../../../../../introduction-1/soils/soils.sol/soil_k.md)) via [`smp_filter.f90#L112-L116`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L112-L116) |

### Changes from SWAT 2009

* SWAT+ retains the Eq. 6:5.1.4 regression coefficients and evaluates them separately on both treated filter-strip segments using each segment's bounded runoff reduction, with 0–100 percent clipping and area-weighted aggregation over the HRU.
* Filter-strip configuration parameters are assigned through named structural records referenced by land use rather than HRU-level inputs.

### Related literature

* Neitsch et al. (2011), Section 6:5.1.3.2 and Eq. 6:5.1.4, pp. 417–418. Included in the [theory references](../../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 417–418](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=444).
* White and Arnold (2009), Dillaha et al. (1989), and Lee et al. (2000) document the regression development and field observations discussed above (included in the [theory references](../../../../references.md)).
