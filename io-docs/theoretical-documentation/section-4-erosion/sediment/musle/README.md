# MUSLE

The Modified Universal Soil Loss Equation (Williams, 1995) is:

$$sed = 11.8\,\left(10\,Q_{\text{surf}}\,q_{\text{peak}}\,\text{area}_{\text{hru}}\right)^{0.56}\,K_{\text{USLE}}\,C_{\text{USLE}}\,P_{\text{USLE}}\,LS_{\text{USLE}}\,CFRG \qquad \text{4:1.1.1}$$

where:

* $sed$ is the sediment yield on a given day (metric tons),
* $Q_{\text{surf}}$ is the surface runoff depth (mm H2O),
* $q_{\text{peak}}$ is the peak runoff rate ($\text{m}^{3}\text{/s}$),
* $\text{area}_{\text{hru}}$ is the area of the HRU (ha),
* $K_{\text{USLE}}$ is the USLE soil erodibility factor ($0.013\text{ metric ton m}^{2}\text{ hr/(m}^{3}\text{ metric ton cm)}$),
* $C_{\text{USLE}}$ is the USLE cover and management factor (dimensionless),
* $P_{\text{USLE}}$ is the USLE support practice factor (dimensionless),
* $LS_{\text{USLE}}$ is the USLE topographic factor (dimensionless), and
* $CFRG$ is the coarse fragment factor (dimensionless).

Surface runoff depth and peak runoff rate calculations are owned by [Chapter 2:1](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) ([Peak Runoff Rate](../../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/README.md) and [Surface Runoff Lag](../../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.4-surface-runoff-lag.md)). The individual USLE erosion factors are documented in the pages that follow.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily MUSLE sediment yield | 4:1.1.1 | Direct. Pre-multiplies $11.8\,K_{\text{USLE}}\,P_{\text{USLE}}\,LS_{\text{USLE}}\,CFRG$ into `hru(j)%lumv%usle_mult` and evaluates `sedyld(j)` in [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L51-L55) whenever `surfq(j) > 1.e-6` and `qp_cms > 1.e-6`. |

During initialization ([`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L78-L80)) and land-use change actions ([`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1025-L1027)), SWAT+ pre-multiplies $11.8\,K_{\text{USLE}}\,P_{\text{USLE}}\,LS_{\text{USLE}}\,CFRG$ into `hru(j)%lumv%usle_mult`.

[`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L78-L80)

```fortran
      rock = Exp(-.053 * soil(j)%phys(1)%rock)
      hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
```

On days with `surfq(j) > 1.e-6` and `qp_cms > 1.e-6`, [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L51-L55) combines `usle_cfac(j)` with `hru(j)%lumv%usle_mult` and computes `sedyld(j)`. Snow-cover adjustment ([`ero_ysed.f90#L64-L71`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L64-L71)) and diagnostic USLE comparison ([`ero_ysed.f90#L80-L81`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L80-L81)) in the same subroutine are owned by [Snow Cover Effects](../snow-cover-effects.md) and [USLE](../usle/README.md).

[`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L51-L55)

```fortran
      cklsp(j) = usle_cfac(j) * hru(j)%lumv%usle_mult
      rock = Exp(-.053 * soil(j)%phys(1)%rock)

      !! compute sediment yield with musle - t
      sedyld(j) = (10. * surfq(j) * qp_cms * hru(j)%area_ha) ** .56 * cklsp(j)
```

In [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L51-L55), the factor `10.` converts runoff depth times area (`mm * ha`) into runoff volume ($\text{m}^{3}$), while `11.8` is already folded into `hru(j)%lumv%usle_mult`. Line 62 floors negative `sedyld(j)` at `0.` ([`ero_ysed.f90#L62`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L62)); lines 56–60 contain a commented-out APEX alternative; local `rock` on line 52 is unused because `CFRG` enters through `usle_mult`; `surfq(j)` equals unlagged daily runoff because [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L61-L66) comments out `sq_surfst` before computing `qp_cms`; line 89 executes a self-assignment no-op (`ero_output(j)%n_events = ero_output(j)%n_events`, [`ero_ysed.f90#L89`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L89)); and from source reading, calibrating `usle_p`, `slope`, or `slope_len` in [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L88-L110) updates those fields after initialization without recomputing `usle_ls` or `usle_mult`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $sed$ (metric tons) | `sedyld(j)` | Calculated daily in [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L55) |
| $Q_{\text{surf}}$ (mm H2O) | `surfq(j)` | Daily HRU surface runoff; see [Chapter 2:1](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |
| $q_{\text{peak}}$ ($\text{m}^{3}\text{/s}$) | `qp_cms` | Peak runoff rate; see [Peak Runoff Rate](../../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/README.md) |
| $\text{area}_{\text{hru}}$ (ha) | `hru(j)%area_ha` | Copied from `ob(iob)%area_ha` ([area](../../../../introduction-1/connectivity/hru.con/area.md) in `hru.con`) |
| $K_{\text{USLE}}$ | `soil(j)%ly(1)%usle_k` | Folded into `hru(j)%lumv%usle_mult` (with `11.8`); see [Soil Erodibility Factor](soil-erodibility-factor.md) |
| $C_{\text{USLE}}$ | `usle_cfac(j)` | Owned by [Cover and Management Factor](cover-and-management-factor.md) |
| $P_{\text{USLE}}$ | `hru(j)%lumv%usle_p` | Folded into `hru(j)%lumv%usle_mult`; see [Support Practice Factor](support-practice-factor.md) |
| $LS_{\text{USLE}}$ | `hru(j)%lumv%usle_ls` | Folded into `hru(j)%lumv%usle_mult`; see [Topographic Factor](topographic-factor.md) |
| $CFRG$ | `Exp(-.053 * soil(j)%phys(1)%rock)` | Folded into `hru(j)%lumv%usle_mult`; see [Coarse Fragment Factor](coarse-fragment-factor.md) |

### Changes from SWAT 2009

* Precomputes $11.8\,K_{\text{USLE}}\,P_{\text{USLE}}\,LS_{\text{USLE}}\,CFRG$ in a composite HRU multiplier during initialization and land-use change actions instead of applying $11.8$ inside the daily MUSLE equation.
* Explicitly multiplies surface runoff depth by 10 and HRU area to obtain runoff volume in cubic meters inside the runoff-energy term; SWAT 2009 Technical Report 406 printed Eq. 4:1.1.1 without the explicit factor of 10 while labeling $Q_{\text{surf}}$ as surface runoff volume in mm H2O/ha.
* Evaluates daily MUSLE sediment yield using unlagged daily surface runoff because surface runoff lag is executed later in the HRU step.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.1, Eq. 4:1.1.1, pp. 252–253. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=277)
* Williams, J. R. (1975b). Sediment-yield prediction with universal equation using runoff energy factor. In *Present and Prospective Technology for Predicting Sediment Yield and Sources*, ARS-S-40, USDA Agricultural Research Service, 244–252.
* Williams, J. R. (1995). The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology* (pp. 909–1000). Water Resources Publications.
