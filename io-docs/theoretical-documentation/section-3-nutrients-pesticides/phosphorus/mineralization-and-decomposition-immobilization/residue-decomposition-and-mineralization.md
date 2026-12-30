# Residue Decomposition & Mineralization

Decomposition and mineralization of the fresh organic phosphorus pool are controlled by a daily decay rate constant $\delta_{\text{ntr},ly}$. The decay rate depends on the residue C:N and C:P ratios, soil temperature, and soil water; it is defined, together with the ratios, on the [nitrogen residue page](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md) and is not repeated here.

These equations apply to residue within the soil layers, in every layer whose temperature is above $0\,^\circ\text{C}$. Surface residue is handled separately.

Phosphorus mineralized from the residue fresh organic P pool is:

$$P_{\text{minf},ly} = 0.8\, \delta_{\text{ntr},ly}\, \text{orgP}_{\text{frsh},ly} \qquad \text{3:2.2.1}$$

where:

* $P_{\text{minf},ly}$ is the phosphorus mineralized from the fresh organic P pool ($\text{kg P}\,\text{ha}^{-1}$),
* $\delta_{\text{ntr},ly}$ is the residue decay rate constant (dimensionless), and
* $\text{orgP}_{\text{frsh},ly}$ is the phosphorus in the fresh organic pool ($\text{kg P}\,\text{ha}^{-1}$).

Phosphorus mineralized from the fresh organic pool is added to the labile (solution) P pool.

Phosphorus decomposed from the fresh organic pool is:

$$P_{\text{dec},ly} = 0.2\, \delta_{\text{ntr},ly}\, \text{orgP}_{\text{frsh},ly} \qquad \text{3:2.2.2}$$

where:

* $P_{\text{dec},ly}$ is the phosphorus decomposed from the fresh organic P pool ($\text{kg P}\,\text{ha}^{-1}$),
* $\delta_{\text{ntr},ly}$ is the residue decay rate constant (dimensionless), and
* $\text{orgP}_{\text{frsh},ly}$ is the phosphorus in the fresh organic pool ($\text{kg P}\,\text{ha}^{-1}$).

Phosphorus decomposed from the fresh organic pool is added to the humic organic P pool.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Fresh organic P mineralization | 3:2.2.1 | Direct (corresponds to SWAT 2009 Eq. 3:2.2.10). Splits `0.8 * decomp%p` into labile P (`mp(k)%lab`) across all soil layers in `nut_nminrl` (subsurface residue) and into `mp(1)%lab` in `rsd_decomp` (surface residue; note `rsd_decomp` overwrites `decr = bsn_prm%decr_min`). |
| Fresh organic P humification | 3:2.2.2 | Divergent (corresponds to SWAT 2009 Eq. 3:2.2.11). Sends `0.2 * decomp%p` to `hsta(k)%p` in `nut_nminrl` but to `hact(1)%p` in `rsd_decomp` (which static-carbon humus P mineralization never reads). |
| Daily residue P output summary | — | Divergent. `hnb_d(j)%rsd_laborg_p` is incremented only in `rsd_decomp`, then immediately zeroed by `nut_nminrl`. |

In static-carbon mode (`bsn_cc%cswat == 0`), subsurface residue P per plant in each layer is partitioned in [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L191-L192):

[`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L191-L192)

```fortran
          soil1(j)%mp(k)%lab = soil1(j)%mp(k)%lab + .8 * decomp%p
          soil1(j)%hsta(k)%p = soil1(j)%hsta(k)%p + .2 * decomp%p
```

Surface residue P per plant is added to layer 1 labile P and active humus P in [`rsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rsd_decomp.f90#L122-L123):

[`rsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rsd_decomp.f90#L122-L123)

```fortran
          soil1(j)%mp(1)%lab = soil1(j)%mp(1)%lab + .8 * decomp%p
          soil1(j)%hact(1)%p = soil1(j)%hact(1)%p + .2 * decomp%p
```

and the surface residue P summary is accumulated in [`rsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rsd_decomp.f90#L127):

[`rsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rsd_decomp.f90#L127)

```fortran
          hnb_d(j)%rsd_laborg_p = hnb_d(j)%rsd_laborg_p + .8 * decomp%p
```

The humic P pool receiving the $20\%$ share differs between the two routines. `nut_nminrl` adds it to `soil1(j)%hsta(k)%p`, which humus P mineralization draws from ([Humus Mineralization](humus-mineralization.md)), whereas `rsd_decomp` adds it to `soil1(j)%hact(1)%p`, which static-carbon humus P mineralization never reads. Under static carbon, layer-1 surface residue P humified here therefore enters a pool that is not mineralized by `nut_nminrl` (a suspected model defect, from source reading). The surface decay rate is also lost: `rsd_decomp` overwrites `decr = bsn_prm%decr_min` at [`rsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rsd_decomp.f90#L114) (a suspected model defect, from source reading). The daily output is lost too: `hnb_d(j)%rsd_laborg_p` is zeroed in [`rsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rsd_decomp.f90#L67), [incremented](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rsd_decomp.f90#L127), and then zeroed again at [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L88) immediately afterward in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L388-L394), leaving [`rsd\_laborg\_p`](../../../../swat+-output-files/nutrient-balance/rsd_laborg_p.md) zero in static-carbon mode (a suspected model defect, from source reading). The decay rate `decr` and C:N / C:P ratios are owned by the [nitrogen residue page](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md). When the coupled Century carbon model is active (`bsn_cc%cswat == 2`), these routines are replaced by the [Carbon](../../carbon/README.md) routines.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $P_{\text{minf},ly}$ | `.8 * decomp%p` | Mineralized residue P added to `soil1(j)%mp(k)%lab` ($\text{kg P}\,\text{ha}^{-1}$) |
| $P_{\text{dec},ly}$ | `.2 * decomp%p` | Humified residue P added to `soil1(j)%hsta(k)%p` (`nut_nminrl`) or `soil1(j)%hact(1)%p` (`rsd_decomp`) ($\text{kg P}\,\text{ha}^{-1}$) |
| $\delta_{\text{ntr},ly}$ | `decr` | Residue decay rate owned by [3:1.2.2](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md); depends on [`plnt\_decomp`](../../../../introduction-1/databases/plants.plt/plnt_decomp.md) (overwritten by `bsn_prm%decr_min` in `rsd_decomp`) |
| $\text{orgP}_{\text{frsh},ly}$ | `rsd_om%p` or `pl_mass(j)%abg_rsd(ipl)%p` | Subsurface layer residue P or surface residue P ($\text{kg P}\,\text{ha}^{-1}$) |

### Changes from SWAT 2009

* Equations 3:2.2.1–3:2.2.2 on this page are SWAT 2009 Eqs. 3:2.2.10–3:2.2.11, unchanged.
* The C:N and C:P ratios and the decay rate (SWAT 2009 Eqs. 3:2.2.6–3:2.2.9) have revised forms, given on the [nitrogen residue page](../../chapter-3-1-nitrogen/3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md).
* Decomposition takes place in all soil layers and for each plant, with surface residue handled separately.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:2.2.2, Eqs. 3:2.2.6–3:2.2.11, pp. 212–213. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=236)
