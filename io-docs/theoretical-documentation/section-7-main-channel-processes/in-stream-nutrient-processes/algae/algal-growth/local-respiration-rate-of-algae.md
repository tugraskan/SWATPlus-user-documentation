# Local Respiration Rate of Algae

The local respiration or death rate of algae represents the net effect of three processes: the endogenous respiration of algae, the conversion of algal phosphorus to organic phosphorus, and the conversion of algal nitrogen to organic nitrogen. The user defines the local respiration rate of algae at $20\,^\circ\text{C}$. The respiration rate is adjusted to the local water temperature using the relationship:

$$
\rho_a = \rho_{a,20} \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.1.15}
$$

where:

- $\rho_a$ is the local respiration rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\rho_{a,20}$ is the local algal respiration rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $T_{\text{water}}$ is the average water temperature for the day or hour ($^\circ\text{C}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.1.15 Respiration rate | $\rho_a = \rho_{a,20} \cdot 1.047^{(T_{\text{water}} - 20)}$ | **Direct**. The rate is computed, but the biomass balance that uses it has no effect. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L211) |

The code subtracts the adjusted respiration rate from the adjusted growth rate:

[`ch_watqual4.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L211)

```fortran
        factk = Theta(gra,thgra,wtmp) - Theta(ch_nut(jnut)%rhoq, thrho, wtmp)
```

The function `Theta` applies the temperature factor `thrho = 1.047`. [ch_read_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L72) replaces zero or negative entries with 2.5, and [ch_read_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L88) divides the rate by the number of time steps per day.

The net rate is passed to a solver that returns the incoming biomass (see [Algal Growth](README.md)). Respiration therefore does not change algae, organic nutrients, or dissolved oxygen.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Rate at 20 °C $\rho_{a,20}$ (1/day) | `ch_nut(jnut)%rhoq` | [alg\_resp](../../../../../introduction-1/channels/nutrients.cha/alg_resp.md); 2.5 when the entry is zero or negative. Divided by the number of time steps per day |
| Adjusted rate $\rho_a$ (1/day) | `Theta(ch_nut(jnut)%rhoq, thrho, wtmp)` | Calculated |
| Water temperature $T_{\text{water}}$ (°C) | `wtmp` | Air-temperature regression, at least 0.1 °C |

### Changes from SWAT 2009

SWAT+ keeps the temperature relationship. The replacement value for a missing rate rose from 0.3 to 2.5 per day.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.1.2.2, Eq. 7:3.1.17 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
