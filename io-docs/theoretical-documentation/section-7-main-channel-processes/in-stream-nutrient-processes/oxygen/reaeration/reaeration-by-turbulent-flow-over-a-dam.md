# Reaeration By Turbulent Flow Over A Dam

Reaeration can occur when water falls over a dam, weir, or other structure in a stream. In legacy SWAT formulations, a structure aeration step is added along the stream wherever flow over a structure occurs. The amount of reaeration that occurs is a function of the oxygen deficit above the structure and a reaeration coefficient:

$$\Delta Ox_{\text{str}} = D_a - D_b = D_a\left(1 - \frac{1}{rea}\right) \qquad \text{7:3.5.10}$$

where $\Delta Ox_{\text{str}}$ is the change in dissolved oxygen concentration ($\text{mg O}_{2}\text{/L}$), $D_a$ is the oxygen deficit above the structure ($\text{mg O}_{2}\text{/L}$), $D_b$ is the oxygen deficit below the structure ($\text{mg O}_{2}\text{/L}$), and $rea$ is the reaeration coefficient.

The oxygen deficit above the structure $D_a$ is calculated:

$$D_a = Ox_{\text{sat}} - Ox_{\text{str}} \qquad \text{7:3.5.11}$$

where $Ox_{\text{sat}}$ is the equilibrium saturation oxygen concentration ($\text{mg O}_{2}\text{/L}$) and $Ox_{\text{str}}$ is the dissolved oxygen concentration in the stream ($\text{mg O}_{2}\text{/L}$).

Butts and Evans (1983) document the following relationship to estimate the reaeration coefficient:

$$rea = 1 + 0.38 \cdot coef_a \cdot coef_b \cdot h_{\text{fall}} \cdot (1 - 0.11 \cdot h_{\text{fall}}) \cdot (1 + 0.046 \cdot \overline{T}_{\text{water}}) \qquad \text{7:3.5.12}$$

where $rea$ is the reaeration coefficient, $coef_a$ is an empirical water quality factor, $coef_b$ is an empirical dam aeration coefficient, $h_{\text{fall}}$ is the height through which water falls ($\text{m}$), and $\overline{T}_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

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

**Classification: Not implemented in SWAT+ (`channel_nut_data`, `ch_watqual4`, and `sd_channel_control3` contain no `aeration_coef` or structure dam-reaeration step).**

In SWAT+, [channel_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/channel_data_module.f90) declares the oxygen stoichiometry fields (`ai3`–`ai6`) for `ch_watqual4` without any dam-reaeration parameters (`rea`, `coef_a`, `coef_b`, or `h_fall`), and neither [ch_watqual4](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) nor [sd_channel_control3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90) implements Equations 7:3.5.10–7:3.5.12:

[channel_data_module.f90#L141-L144](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/channel_data_module.f90#L141-L144)

```fortran
        real :: ai3 = 1.60        ! mg O2/mg alg    |the rate of oxygen production per unit of algal photosynthesis
        real :: ai4 = 2.0         ! mg O2/mg alg    |the rate of oxygen uptake per unit of algae respiration
        real :: ai5 = 3.5         ! mg O2/mg N      |the rate of oxygen uptake per unit of NH3 nitrogen oxidation
        real :: ai6 = 1.07        ! mg O2/mg N      |the rate of oxygen uptake per unit of NO2 nitrogen oxidation
```

Table 7:3-5 lists SWAT+ channel nutrient parameters (`nutrients.cha`) and status for all variables entering the in-stream oxygen balance (reconciling legacy `.swq`, `.wwq`, and `.fig` names).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| `RK2` ($\kappa_{2,20}$, $1/\text{day}$) | `ch_nut(jnut)%rk2` (`default 1.0`) | [air\_rt](../../../../../introduction-1/channels/nutrients.cha/air_rt.md) in `nutrients.cha` |
| `AI3` ($\alpha_3$, $\text{mg O}_{2}/\text{mg alg}$) | `ch_nut(jnut)%ai3` (`default 1.60`) | [alg\_o2\_prod](../../../../../introduction-1/channels/nutrients.cha/alg_o2_prod.md) in `nutrients.cha` |
| `AI4` ($\alpha_4$, $\text{mg O}_{2}/\text{mg alg}$) | `ch_nut(jnut)%ai4` (`default 2.0`) | [alg\_o2\_resp](../../../../../introduction-1/channels/nutrients.cha/alg_o2_resp.md) in `nutrients.cha` |
| `RHOQ` ($\rho_{a,20}$, $1/\text{day}$) | `ch_nut(jnut)%rhoq` (`default 2.5`) | [alg\_resp](../../../../../introduction-1/channels/nutrients.cha/alg_resp.md) in `nutrients.cha` |
| `RK1` ($\kappa_{1,20}$, $1/\text{day}$) | `ch_nut(jnut)%rk1` (`default 1.71`) | [cbn\_bod\_co](../../../../../introduction-1/channels/nutrients.cha/cbn_bod_co.md) in `nutrients.cha` |
| `RK4` ($\kappa_{4,20}$, $\text{mg O}_{2}/(\text{m}^2\cdot\text{day})$) | `ch_nut(jnut)%rk4` (`default 2.0`) | [ben\_bod](../../../../../introduction-1/channels/nutrients.cha/ben_bod.md) in `nutrients.cha` |
| `AI5` ($\alpha_5$, $\text{mg O}_{2}/\text{mg N}$) | `ch_nut(jnut)%ai5` (`default 3.5`) | [o2\_nh3n](../../../../../introduction-1/channels/nutrients.cha/o2_nh3n.md) in `nutrients.cha` |
| `AI6` ($\alpha_6$, $\text{mg O}_{2}/\text{mg N}$) | `ch_nut(jnut)%ai6` (`default 1.07`) | [o2\_no2n](../../../../../introduction-1/channels/nutrients.cha/o2_no2n.md) in `nutrients.cha` |
| `AERATION_COEF` ($rea$) | Not implemented | Legacy `.fig` structure reaeration absent from SWAT+ |

### Related literature

- Butts, T.A., and R.L. Evans. 1983. Small stream channel dam aeration characteristics.

### Changes from SWAT 2009

SWAT+ removes the legacy `.fig` structure command and `AERATION_COEF` turbulent dam reaeration calculation (Equations 7:3.5.10–7:3.5.12).
