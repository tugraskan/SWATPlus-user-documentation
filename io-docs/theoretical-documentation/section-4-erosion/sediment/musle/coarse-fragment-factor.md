# Coarse Fragment Factor

The coarse fragment factor is calculated as an exponential decay function of rock fragment content in the surface soil layer (Williams, 1995):

$$CFRG = \exp\left(-0.053\,rock\right) \qquad \text{4:1.1.15}$$

where $CFRG$ is the coarse fragment factor (dimensionless) and $rock$ is the percent rock fragments in the first soil layer (%).

### Source Code Implementation

**Classification: Direct implementation.** SWAT+ evaluates Equation 4:1.1.15 during HRU hydrological initialization and conservation-practice actions, multiplying $CFRG$ with $K_{USLE}$, $P_{USLE}$, $LS_{USLE}$, and the unit conversion constant `11.8` into `hru(j)%lumv%usle_mult`.

Initial coarse fragment scaling and assembly of `usle_mult` occur in [`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L78-L80):

```fortran
      rock = Exp(-.053 * soil(j)%phys(1)%rock)
      hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
```

Notice two implementation defects identified from source reading: [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L52) recomputes `rock = Exp(-.053 * soil(j)%phys(1)%rock)` into an unused local variable (redundant because `usle_mult` already includes `rock`), and during soft sediment calibration in [`calsoft_sed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/calsoft_sed.f90#L158), `usle_mult` is rebuilt using raw `soil(iihru)%phys(1)%rock` rather than $\exp(-0.053\,\text{rock})$ (and `soil(iihru)%usle_k` rather than layer 1 `soil(iihru)%ly(1)%usle_k`).

Table 4:1-5: SWAT+ input variables that pertain to MUSLE sediment yield.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $CFRG$ | `rock = Exp(-.053 * soil(j)%phys(1)%rock)` | Calculated in `hydro_init` and `actions` |
| $rock$ (%) | `soil(j)%phys(1)%rock` | [rock](../../../../introduction-1/soils/soils.sol/rock.md) in `soils.sol` |
| $K_{USLE}$ | `soil(j)%ly(1)%usle_k` | [usle\_k](../../../../introduction-1/soils/soils.sol/usle_k.md) in `soils.sol` |
| $P_{USLE}$ | `hru(j)%lumv%usle_p` | [usle\_p](../../../../introduction-1/landuse-and-management/cons_practice.lum/usle_p.md) in `cons_practice.lum` |
| $L_{hill}$ (m), $slp$ (m/m) | `hru(j)%topo%slope_len`, `hru(j)%topo%slope` | [slp\_len](../../../../introduction-1/hydrology/topography.hyd/slp_len.md), [slp](../../../../introduction-1/hydrology/topography.hyd/slp.md) in `topography.hyd` |
| $C_{USLE}$ factors | `pldb(idp)%ero_rsdfac`, `pldb(idp)%ero_biofac` | [ero\_rsdfac](../../../../introduction-1/databases/plants.plt/ero_rsdfac.md), [ero\_biofac](../../../../introduction-1/databases/plants.plt/ero_biofac.md) in `plants.plt` |

### Related literature

Williams (1995) gives the exponential rock-fragment cover factor in Equation 4:1.1.15.

### Changes from SWAT 2009

Equation 4:1.1.15 is unchanged. SWAT+ folds `CFRG` together with `11.8 * usle_k * usle_p * usle_ls` into `hru(j)%lumv%usle_mult` and replaces the SWAT 2009 `crop.dat` and `.mgt` inputs in Table 4:1-5 with `plants.plt` (`ero_rsdfac`, `ero_biofac`), `cons_practice.lum` (`usle_p`), and `topography.hyd` (`slp_len`, `slp`).
