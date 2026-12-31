# Sediment Reduction Model

A vegetative filter strip traps sediment by increasing hydraulic resistance (lowering flow velocity and transport capacity) and promoting infiltration (Barfield et al., 1998). Trapping efficiency declines as sediment loading per unit strip area increases (Dosskey et al., 2002). Fitted to 62 literature experiments, the empirical sediment reduction regression combines sediment loading with predicted runoff reduction:

$$
S_R = 79.0 - 1.04 S_L + 0.213 R_R \qquad \text{6:5.1.2}
$$

where:

* $S_R$ is the predicted sediment reduction (%),
* $S_L$ is the sediment loading per unit filter-strip area ($\text{kg/m}^2$), and
* $R_R$ is the bounded segment runoff reduction (%; see Eq. 6:5.1.1 in [Empirical Model Development](empirical-model-development.md)).

Sediment loading alone explained 41 percent of observed variance ($R^2 = 0.41$, $n = 71$); adding runoff reduction improved agreement with the 62 paired observations ($R^2 = 0.65$, Nash–Sutcliffe efficiency 0.64; Figure 6:5-2). The regression is evaluated separately on the broad (90%) and heavily loaded (10%) segments, clipped to 0–100 percent, and weighted by each segment's contributing drainage area over total field area (bypassed runoff receives zero removal).

![Figure 6:5-2. Vegetative filter strip sediment reduction plots: measured sediment reduction versus sediment loading above (y = -1.84x + 90.5, R² = 0.41, n = 71) and predicted versus measured sediment reduction below (y = 0.64x + 30.6, R² = 0.65, NSE = 0.64, n = 62).](../../../../.gitbook/assets/new2.jpg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Sediment reduction $S_R$ | 6:5.1.2 | Direct in [`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L130) using identical coefficients for both segments. |
| Segment loading, weighting, and bypass | Direct | [`smp_filter.f90#L88-L107`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L88-L107) and [`#L132-L135`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L132-L135) normalize `sedyld` to kg/m² over each strip segment and weight by `drain_vfs1` and `drain_vfs2`. |
| Daily gate, 0–100% caps, and nonnegative floor | Code-only safeguard | Requires `vfsi > 0.` ([`hru_control.f90#L607-L611`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L611)) and `surfq(j) > 0.0001` mm ([`smp_filter.f90#L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L84)); clamps segment outputs to `[0., 100.]` and `sedyld >= 0.`. |
| Particle-class deduction order | Modified | [`smp_filter.f90#L134-L174`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L134-L174) computes `sedtrap` from the already-reduced `sedyld(j)` (suspected defect). |
| Active strip with zero `vfsratio` | Modified | [`structure_set_parms.f90#L51-L61`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L61) permits `vfsratio = 0.` while active, dividing by zero at [`smp_filter.f90#L94-L95`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L94-L95) (suspected defect). |

#### Sediment loading, bulk reduction, and particle-class deductions

Incoming `sedyld(j)` (metric tons) may include lateral and tile sediment added earlier in [`swr_latsed.f90#L37-L47`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_latsed.f90#L37-L47). After evaluating segment runoff reductions (`#L112-L120`), [`smp_filter.f90#L124-L135`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L135) computes `sed_remove1` and `sed_remove2`, weights them over HRU area, updates `sedyld(j)`, and then deducts trapped mass sequentially from `lagyld`, `sanyld`, `sagyld`, `silyld`, and `clayld` (`#L137-L174`), which are exported separately in [`hru_hyds.f90#L67`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L67) and [`#L84-L88`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_hyds.f90#L84-L88):

[`smp_filter.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L134-L141)

```fortran
      sedyld(j) = sedyld(j) * (1. - sed_remove / 100.)
      sedyld(j) = Max(0., sedyld(j))

      sedtrap = sedyld(j) * sed_remove / 100.
      xrem = 0.

      if (sedtrap <= lagyld(j)) then
        lagyld(j) = lagyld(j) - sedtrap
```

Both suspected defects—computing `sedtrap` after reducing `sedyld(j)` (under-deducting size classes as $(1-r)rS$ instead of $rS$) and permitting active `vfsratio = 0.`—are recorded in [MODEL_ISSUES.md](../../../../../MODEL_ISSUES.md).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Land-use strip pointer and flag | `vfs`, `vfsi` | Input ([vfs](../../../../introduction-1/landuse-and-management/landuse.lum/vfs.md), [flag](../../../../introduction-1/structural-practices/filterstrip.str/flag.md)) |
| Field-to-strip ratio $D$ | `vfsratio` (`0–300`) | Input ([fld_vfs](../../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md)) |
| Concentrated and bypass fractions | `vfscon`, `vfsch` | Input ([con_vfs](../../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md), [cha_q](../../../../introduction-1/structural-practices/filterstrip.str/cha_q.md)) |
| Top-layer saturated hydraulic conductivity | `soil(j)%phys(1)%k` (mm/h) | Input ([soil_k](../../../../introduction-1/soils/soils.sol/soil_k.md)) |

### Changes from SWAT 2009

* SWAT+ retains Eq. 6:5.1.2 and evaluates it on both treated filter-strip segments with 0–100 percent clipping and area-weighted aggregation over the full HRU.
* Filter-strip configuration parameters are supplied through named structural records referenced by land use rather than HRU-level inputs.

### Related literature

* Neitsch et al. (2011), Section 6:5.1.2, Eq. 6:5.1.2, and Figure 6:5-2, pp. 414–415. Included in the [theory references](../../../references.md). [SWAT 2009 Theoretical Documentation, pp. 414–415](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=441).
* White and Arnold (2009), Barfield et al. (1998), and Dosskey et al. (2002) document the filter-strip model and sediment-trapping background (included in the [theory references](../../../references.md)).
