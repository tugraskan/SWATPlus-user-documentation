# Coarse Fragment Factor

The coarse fragment factor is calculated as an exponential decay function of rock fragment content in the surface soil layer (Williams, 1995):

$$CFRG = \exp\left(-0.053\,rock\right) \qquad \text{4:1.1.13}$$

where:
* $CFRG$ is the coarse fragment factor (dimensionless),
* $rock$ is the percent rock fragments in the first soil layer (%).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Coarse fragment factor | 4:1.1.13 | Direct. Evaluates $\exp(-0.053\,\text{rock})$ during HRU initialization and conservation-practice actions, folding `CFRG` into `hru(j)%lumv%usle_mult`. |

Initial coarse fragment scaling and assembly of `usle_mult` occur in [`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L78-L80):

[`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L78-L80)

```fortran
      rock = Exp(-.053 * soil(j)%phys(1)%rock)
      hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
```

Notice two implementation defects identified from source reading: [`ero_ysed.f90#L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L52) recomputes `rock = Exp(-.053 * soil(j)%phys(1)%rock)` into an unused local variable (redundant because `usle_mult` already includes `rock`), and during soft sediment calibration in [`calsoft_sed.f90#L158`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/calsoft_sed.f90#L158), `usle_mult` is rebuilt using raw `soil(iihru)%phys(1)%rock` rather than $\exp(-0.053\,\text{rock})$ (and `soil(iihru)%usle_k` rather than layer 1 `soil(iihru)%ly(1)%usle_k`). Hard calibration of `rock` on layer 1 in [`cal_parm_select.f90#L317-L324`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L317-L324) recomputes `usle_mult` correctly.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $CFRG$ | `rock = Exp(-.053 * soil(j)%phys(1)%rock)` | Calculated in `hydro_init`, `actions`, and `cal_parm_select` |
| $rock$ (%) | `soil(j)%phys(1)%rock` | [rock](../../../../introduction-1/soils/soils.sol/rock.md) in `soils.sol` |

### Changes from SWAT 2009

Equation 4:1.1.13 (SWAT 2009 Equation 4:1.1.15, renumbered after replacing Equations 4:1.1.10–4:1.1.11 in [Cover and Management Factor](cover-and-management-factor.md)) is unchanged. SWAT+ folds `CFRG` together with `11.8 * usle_k * usle_p * usle_ls` into `hru(j)%lumv%usle_mult` and replaces the SWAT 2009 `crop.dat` and `.mgt` inputs in Table 4:1-5 with `plants.plt` (`ero_rsdfac`, `ero_biofac`), `cons_practice.lum` (`usle_p`), and `topography.hyd` (`slp_len`, `slp`).

Table 4:1-5: SWAT+ input variables that pertain to MUSLE sediment yield.

| SWAT 2009 parameter | SWAT+ field | Origin |
| --- | --- | --- |
| $rock$ (%) | `soil(j)%phys(1)%rock` | [rock](../../../../introduction-1/soils/soils.sol/rock.md) in `soils.sol` |
| `USLE_K` | `soil(j)%ly(1)%usle_k` | [usle\_k](../../../../introduction-1/soils/soils.sol/usle_k.md) in `soils.sol` |
| `USLE_P` | `hru(j)%lumv%usle_p` | [usle\_p](../../../../introduction-1/landuse-and-management/cons_practice.lum/usle_p.md) in `cons_practice.lum` |
| `SLSUBBSN`, `HRU_SLP` | `hru(j)%topo%slope_len`, `hru(j)%topo%slope` | [slp\_len](../../../../introduction-1/hydrology/topography.hyd/slp_len.md), [slp](../../../../introduction-1/hydrology/topography.hyd/slp.md) in `topography.hyd` |
| `USLE_C` | `pldb(idp)%ero_rsdfac`, `pldb(idp)%ero_biofac` | [ero\_rsdfac](../../../../introduction-1/databases/plants.plt/ero_rsdfac.md), [ero\_biofac](../../../../introduction-1/databases/plants.plt/ero_biofac.md) in `plants.plt` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.1, Eq. 4:1.1.15. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Williams, J. R. (1995). The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology* (pp. 909–1000). Water Resources Publications.
