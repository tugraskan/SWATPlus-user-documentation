# Topographic Factor

The topographic factor, $LS_{\text{USLE}}$, is the expected ratio of soil loss per unit area from a field slope to that from a 22.128-m (72.6-ft) length of uniform 9 percent slope under otherwise identical conditions (Wischmeier and Smith, 1978). The topographic factor is calculated:

$$LS_{\text{USLE}} = \left(\frac{L_{\text{hill}}}{22.128}\right)^m \left(65.41\,\sin^2\alpha_{\text{hill}} + 4.56\,\sin\alpha_{\text{hill}} + 0.065\right) \qquad \text{4:1.1.14}$$

where:

* $LS_{\text{USLE}}$ is the USLE topographic factor (dimensionless),
* $L_{\text{hill}}$ is the slope length (m),
* $m$ is the exponential term (dimensionless), and
* $\alpha_{\text{hill}}$ is the angle of the slope (rad).

The exponential term $m$ is calculated:

$$m = 0.6\left[1 - \exp(-35.835\,slp)\right] \qquad \text{4:1.1.15}$$

where:

* $m$ is the exponential term (dimensionless), and
* $slp$ is the slope of the HRU expressed as rise over run (m/m).

The relationship between $\alpha_{\text{hill}}$ and $slp$ is:

$$slp = \tan\alpha_{\text{hill}} \qquad \text{4:1.1.16}$$

where:

* $slp$ is the HRU slope (m/m), and
* $\alpha_{\text{hill}} = \arctan(slp)$ is the slope angle (rad).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| USLE topographic factor | 4:1.1.14 | Direct. Evaluated once per HRU at initialization using `22.128` m (`72.6` ft) and uncapped `slope_len`. |
| Slope-length exponent | 4:1.1.15 | Direct. Evaluated from `hru(iihru)%topo%slope` in [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L374). |
| Slope-angle relation | 4:1.1.16 | Direct. Evaluates `Sin(Atan(hru(iihru)%topo%slope))` in [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L375). |

Topographic factor initialization occurs in [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L373-L378):

[`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L373-L378)

```fortran
        icp = lum_str(ilum)%cons_prac
        xm = .6 * (1. - Exp(-35.835 * hru(iihru)%topo%slope))
        sin_sl = Sin(Atan(hru(iihru)%topo%slope))
        sl_len = amin1 (hru(iihru)%topo%slope_len, cons_prac(icp)%sl_len_mx)
        hru(iihru)%lumv%usle_ls = (hru(iihru)%topo%slope_len / 22.128) ** xm *          &
                      (65.41 * sin_sl * sin_sl + 4.56 * sin_sl + .065)
```

Three implementation details apply from source reading: first, [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L376-L378) computes the capped slope length `sl_len = amin1(hru(iihru)%topo%slope_len, cons_prac(icp)%sl_len_mx)` on line 376, but line 377 uses raw `hru(iihru)%topo%slope_len` instead of `sl_len`, so conservation-practice maximum slope-length limits (`sl_len_mx`) do not alter `usle_ls`; second, during soft sediment calibration in [`calsoft_sed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/calsoft_sed.f90#L157), `usle_ls` is recomputed using `hru(iihru)%topo%slope / 22.128` rather than `slope_len / 22.128`; and third, hard calibration of `slope` or `slope_len` in [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L104-L110) updates those fields after initialization without recomputing `usle_ls` or `usle_mult`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $LS_{\text{USLE}}$ | `hru(iihru)%lumv%usle_ls` | Computed during HRU initialization in [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L377-L378) |
| $L_{\text{hill}}$ (m) | `hru(iihru)%topo%slope_len` | [slp\_len](../../../../introduction-1/hydrology/topography.hyd/slp_len.md) in `topography.hyd` (uncapped by [slp\_len\_max](../../../../introduction-1/landuse-and-management/cons_practice.lum/slp_len_max.md)) |
| $slp$ (m/m) | `hru(iihru)%topo%slope` | [slp](../../../../introduction-1/hydrology/topography.hyd/slp.md) in `topography.hyd` |
| $m$ | `xm` | Computed from `hru(iihru)%topo%slope` |
| $\alpha_{\text{hill}}$ (rad) | `Atan(hru(iihru)%topo%slope)` | Used directly in `sin_sl = Sin(Atan(hru(iihru)%topo%slope))` |

### Changes from SWAT 2009

* Equations 4:1.1.14–4:1.1.16 preserve SWAT 2009 Equations 4:1.1.12–4:1.1.14 (renumbered after adding Equations 4:1.1.10–4:1.1.13 in the preceding two pages).
* Uses the more precise unit-plot length constant 22.128 m (72.6 ft) rather than the rounded 22.1 m printed in Technical Report 406.
* Introduces a maximum slope-length input in the conservation-practice lookup file.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.1, Eqs. 4:1.1.12–4:1.1.14, p. 259. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=284)
* Wischmeier, W. H., and D. D. Smith. (1978). *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*. Agriculture Handbook No. 537, USDA Science and Education Administration.
