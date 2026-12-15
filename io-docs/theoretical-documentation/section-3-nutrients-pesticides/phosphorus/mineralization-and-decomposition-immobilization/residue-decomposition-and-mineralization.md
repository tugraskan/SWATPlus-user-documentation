# Residue Decomposition & Mineralization

Decomposition and mineralization of the fresh organic phosphorus pool are controlled by a daily decay rate constant $\delta_{\text{ntr},ly}$. The decay rate depends on the residue C:N and C:P ratios, soil temperature and soil water; it is defined, together with the ratios, on the [nitrogen residue page](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md) and is not repeated here.

Phosphorus mineralized from the residue fresh organic P pool is:

$$P_{\text{minf},ly} = 0.8\, \delta_{\text{ntr},ly}\, \text{orgP}_{\text{frsh},ly} \qquad \text{3:2.2.10}$$

where $P_{\text{minf},ly}$ is the phosphorus mineralized from the fresh organic P pool (kg P/ha), $\delta_{\text{ntr},ly}$ is the residue decay rate constant, and $\text{orgP}_{\text{frsh},ly}$ is the phosphorus in the fresh organic pool (kg P/ha). Phosphorus mineralized from the fresh organic pool is added to the labile (solution) P pool.

Phosphorus decomposed from the fresh organic pool is:

$$P_{\text{dec},ly} = 0.2\, \delta_{\text{ntr},ly}\, \text{orgP}_{\text{frsh},ly} \qquad \text{3:2.2.11}$$

where $P_{\text{dec},ly}$ is the phosphorus decomposed from the fresh organic P pool (kg P/ha), and the other symbols are as above. Phosphorus decomposed from the fresh organic pool is added to the humic organic P pool.

### Source Code Implementation

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| **3:2.2.10** ($P_{\text{minf},ly}$) | **Direct** — The decomposed residue P (`decomp%p`, already equal to the decay fraction times the residue P) is split 0.8 to labile P. Subsurface residue is handled in every layer in `nut_nminrl`; surface residue in layer 1 in `rsd_decomp`. |
| **3:2.2.11** ($P_{\text{dec},ly}$) | **Divergent** — 0.2 of `decomp%p` goes to `hsta%p` in `nut_nminrl` but to `hact(1)%p` in `rsd_decomp`. |
| Residue P summary `rsd_laborg_p` | **Divergent** — Incremented only in `rsd_decomp`, then reset by `nut_nminrl` (see below). |

Subsurface residue P in [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L191-L192):

```fortran
          soil1(j)%mp(k)%lab = soil1(j)%mp(k)%lab + .8 * decomp%p
          soil1(j)%hsta(k)%p = soil1(j)%hsta(k)%p + .2 * decomp%p
```

Surface residue P to labile P and humic P in [`rsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rsd_decomp.f90#L122-L123):

```fortran
          soil1(j)%mp(1)%lab = soil1(j)%mp(1)%lab + .8 * decomp%p
          soil1(j)%hact(1)%p = soil1(j)%hact(1)%p + .2 * decomp%p
```

Surface residue P summary in [`rsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rsd_decomp.f90#L127):

```fortran
          hnb_d(j)%rsd_laborg_p = hnb_d(j)%rsd_laborg_p + .8 * decomp%p
```

The humic P receiving the 20 % share is a different pool in the two routines. `nut_nminrl` adds it to `hsta%p`, the pool that humus mineralization draws from ([Humus Mineralization](humus-mineralization.md)); `rsd_decomp` adds it to `hact(1)%p`, which the static-carbon humus mineralization never reads. In static-carbon mode, layer-1 surface residue P therefore enters a humic pool that is not mineralized by that routine. This comes from source reading; I searched for other writers of these fields in the source and did not run the model.

`hnb_d(j)%rsd_laborg_p` is zeroed in `rsd_decomp` ([line 67](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rsd_decomp.f90#L67)), incremented at line 127, and then zeroed again at the start of `nut_nminrl` ([line 88](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L88)), which runs right after in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L388-L394). Nothing increments it afterwards, so the reported residue P mineralization is zero under static carbon even though labile P is increased. The `nut_nminrl` loop also never adds to it. For the surface `decomp` and the subsurface `decomp` quantities, the decay rate and C:N / C:P ratios are owned by the [nitrogen residue page](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md). With the coupled carbon model the pathway is replaced by the [Carbon](../../carbon/README.md) routines.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $P_{\text{minf},ly}$ | `.8 * decomp%p` | Fraction added to `soil1(j)%mp(k)%lab` (kg P/ha) |
| $P_{\text{dec},ly}$ | `.2 * decomp%p` | Fraction added to `hsta(k)%p` (`nut_nminrl`) or `hact(1)%p` (`rsd_decomp`) (kg P/ha) |
| $\delta_{\text{ntr},ly}\,\text{orgP}_{\text{frsh},ly}$ | `decomp%p` | Decayed residue P; `decr` owned by [3:1.2.2](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md); depends on [plnt\_decomp](../../../../introduction-1/databases/plants.plt/plnt_decomp.md) |
| Labile P pool | `soil1(j)%mp(k)%lab` | Solution P (kg P/ha) |
| Residue P summary | `hnb_d(j)%rsd_laborg_p` | HRU nutrient-balance output (kg P/ha) |

### Changes from SWAT 2009

* The residue C:N and C:P ratios and the decay rate (SWAT 2009 equations 3:2.2.6–3:2.2.9) are no longer written out here; the SWAT+ forms are owned by the nitrogen residue page.
* Surface residue (layer 1) and subsurface residue (all layers, per plant) are handled by two routines, with different humic P pools receiving the decomposed 20 %.

### Related literature

* Neitsch et al. (2011), Section 3:2.2, give equations 3:2.2.6–3:2.2.11 for residue decomposition and fresh organic P mineralization.
* Jones et al. (1984) describe the underlying phosphorus mineralization formulation.
