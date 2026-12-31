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
| USLE topographic factor | 4:1.1.14 | Direct; see known implementation issues below. |
| Slope-length exponent | 4:1.1.15 | Direct. |
| Slope angle | 4:1.1.16 | Direct. Rearranged to find the angle from the slope. |

SWAT+ calculates the factor for each HRU at startup, and again when a decision-table action [changes the land use](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1022):

[`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L373-L378)

```fortran
        icp = lum_str(ilum)%cons_prac
        xm = .6 * (1. - Exp(-35.835 * hru(iihru)%topo%slope))
        sin_sl = Sin(Atan(hru(iihru)%topo%slope))
        sl_len = amin1 (hru(iihru)%topo%slope_len, cons_prac(icp)%sl_len_mx)
        hru(iihru)%lumv%usle_ls = (hru(iihru)%topo%slope_len / 22.128) ** xm *          &
                      (65.41 * sin_sl * sin_sl + 4.56 * sin_sl + .065)
```

The result is part of the stored multiplier used by [MUSLE](README.md), which also describes what happens when slope or slope length is calibrated.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $LS_{\text{USLE}}$ | `hru(iihru)%lumv%usle_ls` | Calculated from the equation above |
| $L_{\text{hill}}$ (m) | `hru(iihru)%topo%slope_len` | Input: [slp\_len](../../../../introduction-1/hydrology/topography.hyd/slp_len.md) in `topography.hyd` |
| $slp$ (m/m) | `hru(iihru)%topo%slope` | Input: [slp](../../../../introduction-1/hydrology/topography.hyd/slp.md) in `topography.hyd` |
| $m$ | `xm` | Calculated from slope |
| $\alpha_{\text{hill}}$ (rad) | `Atan(hru(iihru)%topo%slope)` | Calculated from slope |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **The maximum slope length for a conservation practice has no effect:** SWAT+ [limits the slope length](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L376) to [slp\_len\_max](../../../../introduction-1/landuse-and-management/cons_practice.lum/slp_len_max.md) from `cons_practice.lum`, but the [next line](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L377) uses the original slope length instead (from source reading).
* **Soft calibration of sediment uses slope in place of slope length:** when it adjusts an HRU's slope, [`calsoft_sed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/calsoft_sed.f90#L197) divides the slope by 22.128 instead of the slope length, which makes the factor far too small. The same step also sets the stored multiplier to zero; see [Soil Erodibility Factor](soil-erodibility-factor.md) (from source reading).

</details>

### Changes from SWAT 2009

* The equations are the same, but are numbered 4:1.1.12 to 4:1.1.14 in the SWAT 2009 report.
* The unit plot length is 22.128 m (72.6 ft). The report rounds it to 22.1 m.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.1.4, Eqs. 4:1.1.12–4:1.1.14, p. 259. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=284)
* Wischmeier, W. H., and D. D. Smith. (1978). *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*. Agriculture Handbook No. 537, USDA Science and Education Administration.
