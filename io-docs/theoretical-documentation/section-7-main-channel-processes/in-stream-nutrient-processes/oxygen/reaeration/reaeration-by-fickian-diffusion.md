# Reaeration By Fickian Diffusion

The user defines the reaeration rate at $20\,^\circ\text{C}$. The reaeration rate is adjusted to the local water temperature using the relationship:

$$
\kappa_2 = \kappa_{2,20} \cdot 1.024^{(T_{\text{water}} - 20)} \qquad \text{7:3.5.4}
$$

where:

- $\kappa_2$ is the reaeration rate ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $\kappa_{2,20}$ is the reaeration rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$).
- $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

Oxygen enters the water by molecular diffusion through a thin surface film and by turbulent renewal of that film (Whitman, 1923; Lewis and Whitman, 1924; Higbie, 1935; Danckwerts, 1951). A faster current renews the surface more often, and a deeper reach has more water to supply per unit of surface area.

Field studies provide relationships that can guide the choice of the rate at 20 °C. Churchill et al. (1962) related it to velocity and depth. O'Connor and Dobbins (1958) included the molecular diffusion of oxygen and separated slow, isotropic streams from fast, nonisotropic ones. Owens et al. (1964) studied shallow, fast streams with depths of 0.1 to 3.4 m and velocities of 0.03 to 1.5 m/s. In all three, the rate rises with velocity or slope and falls with depth. SWAT+ takes the rate as an input and does not calculate it from these relationships.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.5.4 Reaeration rate | $\kappa_2 = \kappa_{2,20} \cdot 1.024^{(T_{\text{water}} - 20)}$ | **Direct**. The oxygen balance that uses the rate has no effect. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L269-L270) |
| Empirical estimates of the rate | Not an equation | **Not implemented**. The rate is an input. |

The code adjusts the rate and forms the two reaeration terms of the oxygen balance:

[`ch_watqual4.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L269-L270)

```fortran
        rk2_m = Theta (ch_nut(jnut)%rk2, thrk2, wtmp) * soxy
        rk2_k = Theta (ch_nut(jnut)%rk2, thrk2, wtmp)
```

The temperature factor is `thrk2 = 1.024`. [ch_read_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L100) replaces zero or negative entries with 1.0 per day, and [ch_read_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L117) divides the rate by the number of time steps per day.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Rate at 20 °C $\kappa_{2,20}$ (1/day) | `ch_nut(jnut)%rk2` | [air\_rt](../../../../../introduction-1/channels/nutrients.cha/air_rt.md); 1.0 when the entry is zero or negative. Divided by the number of time steps per day |
| Adjusted rate $\kappa_2$ (1/day) | `rk2_k` | Calculated |
| Water temperature $T_{\text{water}}$ (°C) | `wtmp` | Air-temperature regression, at least 0.1 °C |

### Changes from SWAT 2009

SWAT 2009 listed several empirical estimates of the rate at 20 °C as guidance (equations 7:3.5.5 to 7:3.5.9). SWAT+ keeps the temperature adjustment and reads the rate from input. The replacement value for a missing rate changed from 50 to 1.0 per day.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.5.2.1, Eq. 7:3.5.4–7:3.5.9 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
- Churchill, M.A., H.L. Elmore, and R.A. Buckingham. 1962. The prediction of stream reaeration rates. International Journal of Air and Water  Pollution. 6: 467-504.
- O’Connor, D.J. and W.E. Dobbins. 1958. Mechanism of reaeration in natural streams. Trans. ASCE. 123:641-684.
- Owens, M. R.W. Edwards, and J.W. Gibbs. 1964. Some reaeration studies in streams. International Journal of Air and Water Pollution 8:469-486.
- Whitman, W.G. 1923. The two-film theory of gas adsorption. Chem. Metallurg. Eng. 29:146-148.
- Lewis, W.K. and W.G. Whitman. 1924. Principles of gas absorption. Ind. Eng. Chem. 16:1215-1220.
- Higbie, R. 1935. The rate of adsorption of a pure gas into a still liquid during short periods of exposure. Trans. Amer. Inst. Chem. Engin. 31:365-389.
- Danckwerts, P.V. 1951. Significance of liquid-film coefficients in gas absorption. Ind. Eng. Chem. 43:1460-1467.
