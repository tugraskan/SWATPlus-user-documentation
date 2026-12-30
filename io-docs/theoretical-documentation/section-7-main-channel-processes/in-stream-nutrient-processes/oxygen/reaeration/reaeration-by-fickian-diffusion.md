# Reaeration By Fickian Diffusion

The user defines the reaeration rate at $20\,^\circ\text{C}$. The reaeration rate is adjusted to the local water temperature using the relationship:

$$\kappa_2 = \kappa_{2,20} \cdot 1.024^{(T_{\text{water}} - 20)} \qquad \text{7:3.5.4}$$

where:

- $\kappa_2$ is the reaeration rate (day⁻¹ or hr⁻¹).
- $\kappa_{2,20}$ is the reaeration rate at 20 °C (day⁻¹ or hr⁻¹).
- $T_{\text{water}}$ is the average water temperature (°C).

SWAT+ does not calculate the rate at 20 °C, so the user estimates it and enters it as an input. Several published methods can be used (Brown and Barnwell, 1987). Using field measurements, Churchill, Elmore and Buckingham (1962) derived the relationship:

$$\kappa_{2,20} = 5.03 \cdot v_c^{0.969} \cdot \text{depth}^{-1.673} \qquad \text{7:3.5.5}$$

where:

- $\kappa_{2,20}$ is the reaeration rate at 20 °C (day⁻¹).
- $v_c$ is the average stream velocity (m/s).
- $\text{depth}$ is the average stream depth (m).

O'Connor and Dobbins (1958) accounted for stream turbulence. For streams with low velocities and isotropic conditions:

$$\kappa_{2,20} = 294 \cdot \frac{(D_m \cdot v_c)^{0.5}}{\text{depth}^{1.5}} \qquad \text{7:3.5.6}$$

where:

- $\kappa_{2,20}$ is the reaeration rate at 20 °C (day⁻¹).
- $D_m$ is the molecular diffusion coefficient (m²/day).
- $v_c$ is the average stream velocity (m/s).
- $\text{depth}$ is the average stream depth (m).

For streams with high velocities and nonisotropic conditions:

$$\kappa_{2,20} = 2703 \cdot \frac{D_m^{0.5} \cdot slp^{0.25}}{\text{depth}^{1.25}} \qquad \text{7:3.5.7}$$

where:

- $\kappa_{2,20}$ is the reaeration rate at 20 °C (day⁻¹).
- $D_m$ is the molecular diffusion coefficient (m²/day).
- $slp$ is the slope of the streambed (m/m).
- $\text{depth}$ is the average stream depth (m).

The molecular diffusion coefficient is calculated:

$$D_m = 177 \cdot 1.037^{(\overline{T}_{\text{water}} - 20)} \qquad \text{7:3.5.8}$$

where:

- $D_m$ is the molecular diffusion coefficient (m²/day).
- $\overline{T}_{\text{water}}$ is the average water temperature (°C).

Owens et al. (1964) developed a relationship for shallow, fast-moving streams with depths of 0.1 to 3.4 meters and velocities of 0.03 to 1.5 meters per second:

$$\kappa_{2,20} = 5.34 \cdot \frac{v_c^{0.67}}{\text{depth}^{1.85}} \qquad \text{7:3.5.9}$$

where:

- $\kappa_{2,20}$ is the reaeration rate at 20 °C (day⁻¹).
- $v_c$ is the average stream velocity (m/s).
- $\text{depth}$ is the average stream depth (m).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Temperature adjustment of the reaeration rate | 7:3.5.4 | Direct; see known implementation issues below. |
| Estimates of the rate at 20 °C | 7:3.5.5–7:3.5.7, 7:3.5.9 | Not computed. The user supplies the rate. |
| Molecular diffusion coefficient | 7:3.5.8 | Not computed. |

When inflow is greater than 10⁻⁶ m³/day and flow depth is greater than zero, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L269-L270) adjusts the rate with a coefficient of 1.024:

[ch_watqual4.f90#L269-L270](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L269-L270)

```fortran
        rk2_m = Theta (ch_nut(jnut)%rk2, thrk2, wtmp) * soxy
        rk2_k = Theta (ch_nut(jnut)%rk2, thrk2, wtmp)
```

The rate at 20 °C is entered as [air_rt](../../../../../introduction-1/channels/nutrients.cha/air_rt.md). When the file is read, a value of zero or less is [replaced with 1.0](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L100), and the rate is [divided by the number of time steps per day](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L117).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\kappa_2$ | `rk2_k` | Calculated from the equation above |
| $\kappa_{2,20}$ | `ch_nut(jnut)%rk2` | [air_rt](../../../../../introduction-1/channels/nutrients.cha/air_rt.md); 1.0 if not positive |
| $T_{\text{water}}$ | `wtmp` | Estimate from air temperature |
| $v_c$, $\text{depth}$, $slp$, $D_m$, $\overline{T}_{\text{water}}$ | No code value | Used only to estimate the input rate outside the model |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Reaction step returns its input:** The travel time never exceeds the time step, so [`wq_semianalyt.f90#L47-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wq_semianalyt.f90#L47-L48) returns the starting value and reaeration has no effect on dissolved oxygen (see [Oxygen](../README.md)) (from source reading).

</details>

### Changes from SWAT 2009

- The equations are unchanged.
- The SWAT 2009 input variable RK2 (.swq) is now [air_rt](../../../../../introduction-1/channels/nutrients.cha/air_rt.md), with a documented default of 50.0.

### Related literature

- Brown, L. C., and T. O. Barnwell, Jr. (1987). *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Manual*. EPA/600/3-87/007, U.S. Environmental Protection Agency, Athens, GA.
- Churchill, M. A., H. L. Elmore, and R. A. Buckingham. (1962). The prediction of stream reaeration rates. *International Journal of Air and Water Pollution*, 6, 467–504.
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:3.5.2.1, equations 7:3.5.4–7:3.5.9, pp. 485–486. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=513)
- O'Connor, D. J., and W. E. Dobbins. (1958). Mechanism of reaeration in natural streams. *Transactions of the American Society of Civil Engineers*, 123, 641–684.
- Owens, M., R. W. Edwards, and J. W. Gibbs. (1964). Some reaeration studies in streams. *International Journal of Air and Water Pollution*, 8, 469–486.
