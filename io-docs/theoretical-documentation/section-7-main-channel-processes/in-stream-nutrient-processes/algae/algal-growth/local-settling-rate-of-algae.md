# Local Settling Rate of Algae

The local settling rate of algae represents the net removal of algae due to settling. The user defines the local settling rate of algae at $20\,^\circ\text{C}$. The settling rate is adjusted to the local water temperature using the relationship:

$$
\sigma_1 = \sigma_{1,20} \cdot 1.024^{(T_{\text{water}} - 20)} \qquad \text{7:3.1.16}
$$

where:

- $\sigma_1$ is the local settling rate of algae ($\text{m/day}$ or $\text{m/hr}$).
- $\sigma_{1,20}$ is the local algal settling rate at $20\,^\circ\text{C}$ ($\text{m/day}$ or $\text{m/hr}$).
- $T_{\text{water}}$ is the average water temperature for the day or hour ($^\circ\text{C}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.1.16 Settling rate | $\sigma_1 = \sigma_{1,20} \cdot 1.024^{(T_{\text{water}} - 20)}$ | **Direct**. Used when the depth exceeds 0.001 m. The biomass balance that uses the rate has no effect. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L223-L224) |

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) divides the temperature-adjusted settling velocity by reach depth `rchdep` when `rchdep > 0.001` m:

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L223-L224)

```fortran
        alg_set = 0.
        if (rchdep > 0.001) alg_set = Theta (ch_nut(jnut)%rs1, thrs1, wtmp) / rchdep
```

The temperature factor is `thrs1 = 1.024`. [ch_read_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L92) replaces zero or negative entries with 1.0 m/day, and [ch_read_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L111) divides the rate by the number of time steps per day.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Rate at 20 °C $\sigma_{1,20}$ (m/day) | `ch_nut(jnut)%rs1` | [alg\_stl](../../../../../introduction-1/channels/nutrients.cha/alg_stl.md); 1.0 when the entry is zero or negative. Divided by the number of time steps per day |
| Adjusted rate $\sigma_1$ (m/day) | `Theta(ch_nut(jnut)%rs1, thrs1, wtmp)` | Divided by depth to give `alg_set` |
| Water temperature $T_{\text{water}}$ (°C) | `wtmp` | Air-temperature regression, at least 0.1 °C |

### Changes from SWAT 2009

SWAT+ keeps the temperature relationship of SWAT 2009.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.1.2.3, Eq. 7:3.1.18 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
