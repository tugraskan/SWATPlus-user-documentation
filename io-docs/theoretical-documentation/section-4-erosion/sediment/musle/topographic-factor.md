# Topographic Factor

The topographic factor, $LS_{USLE}$, is the expected ratio of soil loss per unit area from a field slope to that from a 22.1-m length of uniform 9 percent slope under otherwise identical conditions (Wischmeier and Smith, 1978). The topographic factor is calculated:

$$LS_{USLE} = \left(\frac{L_{hill}}{22.1}\right)^m \left(65.41\,\sin^2(\alpha_{hill}) + 4.56\,\sin\alpha_{hill} + 0.065\right) \qquad \text{4:1.1.12}$$

where $L_{hill}$ is the slope length (m), $m$ is the exponential term (dimensionless), and $\alpha_{hill}$ is the angle of the slope (rad). The exponential term $m$ is calculated:

$$m = 0.6\left(1 - \exp(-35.835\,slp)\right) \qquad \text{4:1.1.13}$$

where $slp$ is the slope of the HRU expressed as rise over run (m/m). The relationship between $\alpha_{hill}$ and $slp$ is:

$$slp = \tan\alpha_{hill} \qquad \text{4:1.1.14}$$

where $\alpha_{hill} = \arctan(slp)$ is the slope angle (rad) and $slp$ is the HRU slope (m/m).

### Source Code Implementation

**Classification: Direct implementation.** SWAT+ evaluates Equations 4:1.1.12 to 4:1.1.14 once per HRU during initialization using `22.128` as the reference unit-plot length (72.6 ft converted exactly to meters).

Topographic factor initialization occurs in [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L373-L378):

```fortran
        icp = lum_str(ilum)%cons_prac
        xm = .6 * (1. - Exp(-35.835 * hru(iihru)%topo%slope))
        sin_sl = Sin(Atan(hru(iihru)%topo%slope))
        sl_len = amin1 (hru(iihru)%topo%slope_len, cons_prac(icp)%sl_len_mx)
        hru(iihru)%lumv%usle_ls = (hru(iihru)%topo%slope_len / 22.128) ** xm *          &
                      (65.41 * sin_sl * sin_sl + 4.56 * sin_sl + .065)
```

Notice two implementation details from source reading: first, `plant_init` computes the capped slope length `sl_len = amin1(slope_len, cons_prac(icp)%sl_len_mx)` on line 376, but line 377 uses raw `hru(iihru)%topo%slope_len` instead of `sl_len`, so conservation-practice maximum slope length limits (`sl_len_mx`) do not alter `usle_ls`; second, during soft sediment calibration in [`calsoft_sed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/calsoft_sed.f90#L157), `usle_ls` is recomputed using `hru(iihru)%topo%slope` rather than `slope_len`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $LS_{USLE}$ | `hru(iihru)%lumv%usle_ls` | Computed during HRU initialization in `plant_init` |
| $L_{hill}$ (m) | `hru(iihru)%topo%slope_len` | [slp\_len](../../../../introduction-1/hydrology/topography.hyd/slp_len.md) in `topography.hyd` (uncapped by [slp\_len\_max](../../../../introduction-1/landuse-and-management/cons_practice.lum/slp_len_max.md)) |
| $slp$ (m/m) | `hru(iihru)%topo%slope` | [slp](../../../../introduction-1/hydrology/topography.hyd/slp.md) in `topography.hyd` |
| $m$ | `xm` | Computed from `hru(iihru)%topo%slope` |
| $\sin(\alpha_{hill})$ | `sin_sl` | `Sin(Atan(hru(iihru)%topo%slope))` |

### Related literature

Wischmeier and Smith (1978) formulated the USLE slope-length and steepness factor equations (Equations 4:1.1.12 to 4:1.1.14).

### Changes from SWAT 2009

Equations 4:1.1.12 to 4:1.1.14 are unchanged apart from the exact 72.6-ft unit-plot constant `22.128` m and storing the conservation-practice limit `sl_len_mx` in `cons_practice.lum` (currently bypassed in `usle_ls` calculation).
