# Reaeration By Fickian Diffusion

The user defines the reaeration rate at $20\,^\circ\text{C}$. The reaeration rate is adjusted to the local water temperature using the relationship:

$$\kappa_2 = \kappa_{2,20} \cdot 1.024^{(T_{\text{water}} - 20)} \qquad \text{7:3.5.4}$$

where $\kappa_2$ is the reaeration rate ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\kappa_{2,20}$ is the reaeration rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$), and $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

Numerous methods have been developed to estimate the reaeration rate at $20\,^\circ\text{C}$, $\kappa_{2,20}$ (Brown and Barnwell, 1987). Using field measurements, Churchill, Elmore and Buckingham (1962) derived the relationship:

$$\kappa_{2,20} = 5.03 \cdot v_c^{0.969} \cdot \text{depth}^{-1.673} \qquad \text{7:3.5.5}$$

where $\kappa_{2,20}$ is the reaeration rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$), $v_c$ is the average stream velocity ($\text{m/s}$), and $\text{depth}$ is the average stream depth ($\text{m}$).

O'Connor and Dobbins (1958) incorporated stream turbulence characteristics into their relationships. For streams with low velocities and isotropic conditions:

$$\kappa_{2,20} = 294 \cdot \frac{(D_m \cdot v_c)^{0.5}}{\text{depth}^{1.5}} \qquad \text{7:3.5.6}$$

and for streams with high velocities and nonisotropic conditions:

$$\kappa_{2,20} = 2703 \cdot \frac{D_m^{0.5} \cdot slp^{0.25}}{\text{depth}^{1.25}} \qquad \text{7:3.5.7}$$

where $D_m$ is the molecular diffusion coefficient ($\text{m}^2\text{/day}$), $v_c$ is the average stream velocity ($\text{m/s}$), $slp$ is the slope of the streambed ($\text{m/m}$), and $\text{depth}$ is the average stream depth ($\text{m}$). The molecular diffusion coefficient is calculated:

$$D_m = 177 \cdot 1.037^{(\overline{T}_{\text{water}} - 20)} \qquad \text{7:3.5.8}$$

where $D_m$ is the molecular diffusion coefficient ($\text{m}^2\text{/day}$) and $\overline{T}_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

Owens et al. (1964) developed an equation for shallow, fast-moving streams where the stream depth is $0.1$ to $3.4\,\text{m}$ and velocity is $0.03$ to $1.5\,\text{m/s}$:

$$\kappa_{2,20} = 5.34 \cdot \frac{v_c^{0.67}}{\text{depth}^{1.85}} \qquad \text{7:3.5.9}$$

where $\kappa_{2,20}$ is the reaeration rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$), $v_c$ is the average stream velocity ($\text{m/s}$), and $\text{depth}$ is the average stream depth ($\text{m}$).

### Source Code Implementation

**Classification: Implemented with modifications (Equation 7:3.5.4 is implemented in `ch_watqual4` with user-supplied `air_rt`, while empirical estimation Equations 7:3.5.5–7:3.5.9 are literature reference methods not computed in code and `wq_semianalyt` bypasses the dissolved oxygen step whenever `tday <= rt_delt`).**

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) sets `thrk2 = 1.024`, and [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) computes `rk2_k` and `rk2_m = Theta(ch_nut(jnut)%rk2, thrk2, wtmp) * soxy`:

[ch_watqual4.f90#L47](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L47)

```fortran
      real :: thrk2 = 1.024
```

[ch_watqual4.f90#L269-L270](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L269-L270)

```fortran
        rk2_m = Theta (ch_nut(jnut)%rk2, thrk2, wtmp) * soxy
        rk2_k = Theta (ch_nut(jnut)%rk2, thrk2, wtmp)
```

In [ch_read_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90), nonpositive inputs for `rk2` ([air\_rt](../../../../../introduction-1/channels/nutrients.cha/air_rt.md)) default to `1.0` (`previous 50.0`) before dividing by `real(time%step)`:

[ch_read_nut.f90#L100](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L100)

```fortran
      if (ch_nut(ich)%rk2 <= 0.) ch_nut(ich)%rk2 = 1.0    ! previous 50.0
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\kappa_{2,20}$ (`1/day`) | `ch_nut(jnut)%rk2` (fallback `1.0`, `/ time%step`) | [air\_rt](../../../../../introduction-1/channels/nutrients.cha/air_rt.md) in `nutrients.cha` (`ch_read_nut`) |
| $\theta_{\kappa_2}$ | `thrk2 = 1.024` | Hardcoded in `ch_watqual4` |
| $\kappa_2$ (`1/day`) | `Theta(ch_nut(jnut)%rk2, thrk2, wtmp)` | Computed in `ch_watqual4` (DO update bypassed on `tday <= rt_delt`) |
| Empirical Eqs. 7:3.5.5–7:3.5.9 | Not implemented | Reference equations for choosing `air_rt` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
- Churchill, M.A., H.L. Elmore, and R.A. Buckingham. 1962. The prediction of stream reaeration rates.
- O'Connor, D.J., and W.E. Dobbins. 1958. Mechanism of reaeration in natural streams.
- Owens, M., R.W. Edwards, and J.W. Gibbs. 1964. Some reaeration studies in streams.
