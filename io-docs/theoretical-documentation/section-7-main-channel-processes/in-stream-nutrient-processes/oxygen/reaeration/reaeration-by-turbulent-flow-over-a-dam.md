# Reaeration By Turbulent Flow Over A Dam

Reaeration can occur when water falls over a dam, weir, or other structure in a stream. SWAT 2009 added an aeration step at each structure. SWAT+ does not calculate this process, and the equations below document the historical method. The amount of reaeration that occurs is a function of the oxygen deficit above the structure and a reaeration coefficient:

$$
\Delta Ox_{\text{str}} = D_a - D_b = D_a\left(1 - \frac{1}{rea}\right) \qquad \text{7:3.5.5}
$$

where:

- $\Delta Ox_{\text{str}}$ is the change in dissolved oxygen concentration ($\text{mg O}_{2}\text{/L}$).
- $D_a$ is the oxygen deficit above the structure ($\text{mg O}_{2}\text{/L}$).
- $D_b$ is the oxygen deficit below the structure ($\text{mg O}_{2}\text{/L}$).
- $rea$ is the reaeration coefficient.

The oxygen deficit above the structure $D_a$ is calculated:

$$
D_a = Ox_{\text{sat}} - Ox_{\text{str}} \qquad \text{7:3.5.6}
$$

where:

- $D_a$ is the oxygen deficit above the structure ($\text{mg O}_{2}\text{/L}$).
- $Ox_{\text{sat}}$ is the equilibrium saturation oxygen concentration ($\text{mg O}_{2}\text{/L}$).
- $Ox_{\text{str}}$ is the dissolved oxygen concentration in the stream ($\text{mg O}_{2}\text{/L}$).

Butts and Evans (1983) document the following relationship to estimate the reaeration coefficient:

$$
rea = 1 + 0.38 \cdot coef_a \cdot coef_b \cdot h_{\text{fall}} \cdot (1 - 0.11 \cdot h_{\text{fall}}) \cdot (1 + 0.046 \cdot \overline{T}_{\text{water}}) \qquad \text{7:3.5.7}
$$

where:

- $rea$ is the reaeration coefficient.
- $coef_a$ is an empirical water quality factor.
- $coef_b$ is an empirical dam aeration coefficient.
- $h_{\text{fall}}$ is the height through which water falls ($\text{m}$).
- $\overline{T}_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

The empirical water quality factor $coef_a$ is assigned a value based on stream condition:

- $coef_a = 1.80$ in clean water
- $coef_a = 1.60$ in slightly polluted water
- $coef_a = 1.00$ in moderately polluted water
- $coef_a = 0.65$ in grossly polluted water

The empirical dam aeration coefficient $coef_b$ is assigned a value based on structure type:

- $coef_b = 0.70$ to $0.90$ for a flat broad-crested weir
- $coef_b = 1.05$ for a sharp-crested weir with straight slope face
- $coef_b = 0.80$ for a sharp-crested weir with vertical face
- $coef_b = 0.05$ for sluice gates with submerged discharge

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.5.5 Oxygen gain at a structure | $\Delta Ox_{\text{str}} = D_a - D_b = D_a\left(1 - \frac{1}{rea}\right)$ | **Not implemented**. No structure aeration step exists. |
| 7:3.5.6 Oxygen deficit above the structure | $D_a = Ox_{\text{sat}} - Ox_{\text{str}}$ | **Not implemented**. The deficit is not calculated for a structure. |
| 7:3.5.7 Reaeration coefficient | $rea = 1 + 0.38 \cdot coef_a \cdot coef_b \cdot h_{\text{fall}} \cdot (1 - 0.11 \cdot h_{\text{fall}}) \cdot (1 + 0.046 \cdot \overline{T}_{\text{water}})$ | **Not implemented**. The water quality, dam, and fall height factors are not read. |

The oxygen balance has no term for structures, and the channel input files have no parameters for them:

[`ch_watqual4.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L278-L279)

```fortran
        factm = rk1_m + rk2_m - rs4_k + bc1_m * ch_nut(jnut)%ai5 + bc2_m * ch_nut(jnut)%ai6
        ht3%dox = wq_semianalyt (tday, rt_delt, factm, factk, ht3%dox, ht3%dox)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Terms $\Delta Ox_{\text{str}}$, $D_a$, $D_b$, $rea$ | None | Not implemented |
| Factors $coef_a$, $coef_b$, $h_{\text{fall}}$, $\overline{T}_{\text{water}}$ | None | Not implemented |
| Saturation $Ox_{\text{sat}}$ and oxygen $Ox_{\text{str}}$ (mg/L) | `soxy`, `ht3%dox` | Computed for the oxygen balance only |

### Changes from SWAT 2009

SWAT+ has no counterpart to the structure aeration command of SWAT 2009.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.5.2.2, Eq. 7:3.5.10–7:3.5.12 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Butts, T.A. and R.L. Evans. 1983. Small stream channel dam aeration characteristics. _Journal of Environmental Engineering_ 109(3):555-573.
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
