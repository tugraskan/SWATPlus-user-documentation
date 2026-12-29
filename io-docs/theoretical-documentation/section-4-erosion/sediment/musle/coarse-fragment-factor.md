# Coarse Fragment Factor

The coarse fragment factor is calculated as an exponential decay function of rock fragment content in the surface soil layer (Williams, 1995):

$$CFRG = \exp\left(-0.053\,rock\right) \qquad \text{4:1.1.17}$$

where:

* $CFRG$ is the coarse fragment factor (dimensionless), and
* $rock$ is the percent rock fragments in the first soil layer (%).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Coarse fragment factor | 4:1.1.17 | Direct. Evaluates `Exp(-.053 * soil(j)%phys(1)%rock)` during HRU initialization and conservation-practice actions (with `rock > 98.0` clamped to `98.0`), folding `CFRG` into `hru(j)%lumv%usle_mult`. |

Initial coarse fragment scaling and assembly of `usle_mult` occur in [`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L78-L80), after [`soil_phys_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L80) clamps any `rock` value above `98.0` to `98.0`:

[`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L78-L80)

```fortran
      rock = Exp(-.053 * soil(j)%phys(1)%rock)
      hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
```

Notice two implementation defects identified from source reading: [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L52) recomputes `rock = Exp(-.053 * soil(j)%phys(1)%rock)` into an unused local variable (redundant because `usle_mult` already includes `rock`), and during soft sediment calibration in [`calsoft_sed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/calsoft_sed.f90#L158), `usle_mult` is rebuilt using raw `soil(iihru)%phys(1)%rock` rather than `Exp(-.053 * rock)` (and `soil(iihru)%usle_k` rather than layer 1 `soil(iihru)%ly(1)%usle_k`). Hard calibration of `rock` on layer 1 in [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L317-L324) recomputes `usle_mult` with the exponential factor.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $CFRG$ | `rock = Exp(-.053 * soil(j)%phys(1)%rock)` | Calculated in [`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L78), [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1025), and [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L321) |
| $rock$ (%) | `soil(j)%phys(1)%rock` | [rock](../../../../introduction-1/soils/soils.sol/rock.md) in `soils.sol` (clamped at `98.0`) |

### Changes from SWAT 2009

* Equation 4:1.1.17 (SWAT 2009 Equation 4:1.1.15, renumbered after adding Equations 4:1.1.10–4:1.1.13) is unchanged in mathematical form.
* Folds the coarse fragment factor together with the constant 11.8 and the erodibility, support practice, and topographic factors into a precomputed composite HRU multiplier during initialization.
* Replaces the SWAT 2009 crop and management input files summarized in Table 4:1-5 with the SWAT+ plant database, conservation-practice lookup, and topography files (Table 4:1-5).

Table 4:1-5: SWAT+ input variables that pertain to MUSLE sediment yield.

| SWAT 2009 parameter | SWAT+ field | Origin |
| --- | --- | --- |
| $rock$ (%) | `soil(j)%phys(1)%rock` | [rock](../../../../introduction-1/soils/soils.sol/rock.md) in `soils.sol` |
| `USLE_K` | `soil(j)%ly(1)%usle_k` | [usle\_k](../../../../introduction-1/soils/soils.sol/usle_k.md) in `soils.sol` |
| `USLE_P` | `hru(j)%lumv%usle_p` | [usle\_p](../../../../introduction-1/landuse-and-management/cons_practice.lum/usle_p.md) in `cons_practice.lum` |
| `SLSUBBSN`, `HRU_SLP` | `hru(j)%topo%slope_len`, `hru(j)%topo%slope` | [slp\_len](../../../../introduction-1/hydrology/topography.hyd/slp_len.md), [slp](../../../../introduction-1/hydrology/topography.hyd/slp.md) in `topography.hyd` |
| `USLE_C` | `pldb(idp)%ero_rsdfac`, `pldb(idp)%ero_biofac` | [ero\_rsdfac](../../../../introduction-1/databases/plants.plt/ero_rsdfac.md), [ero\_biofac](../../../../introduction-1/databases/plants.plt/ero_biofac.md) in `plants.plt` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.1, Eq. 4:1.1.15, Table 4:1-5, pp. 259–260. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=284)
* Williams, J. R. (1995). The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology* (pp. 909–1000). Water Resources Publications.
