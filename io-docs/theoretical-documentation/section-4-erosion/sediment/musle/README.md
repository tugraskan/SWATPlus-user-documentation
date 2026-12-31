# MUSLE

The Modified Universal Soil Loss Equation (MUSLE) (Williams, 1975b; Williams, 1995) is:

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

Surface runoff and peak runoff rate are described in [Chapter 2:1](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) and [Peak Runoff Rate](../../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/README.md). The USLE factors are described on the pages that follow.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily MUSLE sediment yield | 4:1.1.1 | Direct. Multiplies the runoff term by the daily cover factor and a stored multiplier that already holds the other factors; see known implementation issues below. |

SWAT+ multiplies $11.8\,K_{\text{USLE}}\,P_{\text{USLE}}\,LS_{\text{USLE}}\,CFRG$ once at startup and stores the result in `hru(j)%lumv%usle_mult`:

[`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L78-L80)

```fortran
      rock = Exp(-.053 * soil(j)%phys(1)%rock)
      hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
```

The multiplier is rebuilt during a run when a decision-table action changes the [land use](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1022-L1027) or the [support practice factor](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1074-L1080).

On days when both `surfq(j)` and `qp_cms` exceed `1.e-6` ([`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L76-L79)), the sediment yield is the runoff term times the cover factor and the stored multiplier:

[`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L51-L55)

```fortran
      cklsp(j) = usle_cfac(j) * hru(j)%lumv%usle_mult
      rock = Exp(-.053 * soil(j)%phys(1)%rock)

      !! compute sediment yield with musle - t
      sedyld(j) = (10. * surfq(j) * qp_cms * hru(j)%area_ha) ** .56 * cklsp(j)
```

The factor `10.` converts runoff depth times area (`mm * ha`) to a volume in cubic meters. `surfq(j)` is the runoff generated that day, before surface runoff lag. The local variable `rock` is not used here because the coarse fragment factor is already in the multiplier.

The same subroutine then applies [snow cover effects](../snow-cover-effects.md) and calculates [USLE](../usle/README.md) soil loss for comparison. With a sub-daily time step, the lag routine replaces this sediment yield with a separate estimate; see [Sediment Lag in Surface Runoff](../sediment-lag-in-surface-runoff.md). HRUs with a wetland, pond, or paddy skip this calculation, but [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L227-L236) uses the same equation when a dry store starts to release water; see [Mass Balance](../../../section-8-water-bodies/sediment-in-water-bodies/mass-balance.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $sed$ (metric tons) | `sedyld(j)` | Calculated daily in [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L55) |
| $Q_{\text{surf}}$ (mm H2O) | `surfq(j)` | Daily HRU surface runoff; see [Chapter 2:1](../../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |
| $q_{\text{peak}}$ ($\text{m}^{3}\text{/s}$) | `qp_cms` | Peak runoff rate; see [Peak Runoff Rate](../../../section-2-hydrology/chapter-2-1-surface-runoff/2-1.3-peak-runoff-rate/README.md) |
| $\text{area}_{\text{hru}}$ (ha) | `hru(j)%area_ha` | Copied from `ob(iob)%area_ha` ([area](../../../../introduction-1/connectivity/hru.con/area.md) in `hru.con`) |
| $K_{\text{USLE}}$ | `soil(j)%ly(1)%usle_k` | Input for the top soil layer: [usle\_k](../../../../introduction-1/soils/soils.sol/usle_k.md) in `soils.sol`; see [Soil Erodibility Factor](soil-erodibility-factor.md) |
| $C_{\text{USLE}}$ | `usle_cfac(j)` | Calculated daily; see [Cover and Management Factor](cover-and-management-factor.md) |
| $P_{\text{USLE}}$ | `hru(j)%lumv%usle_p` | Input: [usle\_p](../../../../introduction-1/landuse-and-management/cons_practice.lum/usle_p.md) in `cons_practice.lum`; see [Support Practice Factor](support-practice-factor.md) |
| $LS_{\text{USLE}}$ | `hru(j)%lumv%usle_ls` | Calculated from slope and slope length; see [Topographic Factor](topographic-factor.md) |
| $CFRG$ | `Exp(-.053 * soil(j)%phys(1)%rock)` | Calculated from top-layer [rock](../../../../introduction-1/soils/soils.sol/rock.md) in `soils.sol`; see [Coarse Fragment Factor](coarse-fragment-factor.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Calibrating the support practice factor, slope, or slope length does not update the stored multiplier:** [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L88-L110) changes `usle_p`, `slope`, or `slope_len` after startup without rebuilding `usle_ls` or `usle_mult`. MUSLE and USLE results stay the same unless something later rebuilds the multiplier. Calibrating [`usle_k`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L330-L335) afterward picks up a new `usle_p`, but not a new slope or slope length (from source reading).

</details>

### Changes from SWAT 2009

* The equation is the same, but the factor of 10 that converts runoff depth times area to a volume is written out. The SWAT 2009 report omits it from Equation 4:1.1.1.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.1, Eq. 4:1.1.1, pp. 252–253. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=277)
* Williams, J. R. (1975b). Sediment-yield prediction with universal equation using runoff energy factor. In *Present and Prospective Technology for Predicting Sediment Yield and Sources*, ARS-S-40, USDA Agricultural Research Service, 244–252.
* Williams, J. R. (1995). The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology* (pp. 909–1000). Water Resources Publications.
