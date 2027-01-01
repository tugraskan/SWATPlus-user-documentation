# 2:2.2.1 Penman-Monteith Method

The Penman–Monteith equation combines components that account for energy needed to sustain evaporation, the strength of the mechanism required to remove the water vapor, and aerodynamic and surface resistance terms. The Penman–Monteith equation is:

$$\lambda E = \frac{\Delta (H_{\text{net}} - G) + \rho_{\text{air}} c_p (e^o_z - e_z) / r_a}{\Delta + \gamma (1 + r_c / r_a)} \qquad \text{2:2.2.2}$$

where:

* $\lambda E$ is the latent heat flux density ($\text{MJ m}^{-2}\text{ d}^{-1}$),
* $E$ is the evaporation rate, as a depth of water ($\text{mm d}^{-1}$),
* $\Delta$ is the slope of the saturation vapor pressure–temperature curve, $de/dT$ ($\text{kPa °C}^{-1}$),
* $H_{\text{net}}$ is the net radiation ($\text{MJ m}^{-2}\text{ d}^{-1}$),
* $G$ is the heat flux density to the ground ($\text{MJ m}^{-2}\text{ d}^{-1}$),
* $\rho_{\text{air}}$ is the air density ($\text{kg m}^{-3}$),
* $c_p$ is the specific heat at constant pressure ($\text{MJ kg}^{-1}\text{ °C}^{-1}$),
* $e^o_z$ is the saturation vapor pressure of air at height $z$ ($\text{kPa}$),
* $e_z$ is the water vapor pressure of air at height $z$ ($\text{kPa}$),
* $\gamma$ is the psychrometric constant ($\text{kPa °C}^{-1}$),
* $r_c$ is the plant canopy resistance ($\text{s m}^{-1}$), and
* $r_a$ is the diffusion resistance of the air layer (aerodynamic resistance) ($\text{s m}^{-1}$).

For well-watered plants under neutral atmospheric stability and assuming logarithmic wind profiles, the Penman–Monteith equation may be written (Jensen et al., 1990):

$$\lambda E_t = \frac{\Delta (H_{\text{net}} - G) + \gamma \cdot K_1 (0.622 \lambda \rho_{\text{air}} / P) (e^o_z - e_z) / r_a}{\Delta + \gamma (1 + r_c / r_a)} \qquad \text{2:2.2.3}$$

where:

* $\lambda$ is the latent heat of vaporization ($\text{MJ kg}^{-1}$),
* $E_t$ is the maximum transpiration rate ($\text{mm d}^{-1}$),
* $K_1$ is a dimension coefficient that gives the two terms in the numerator the same units (for wind speed in $\text{m s}^{-1}$, $K_1 = 8.64 \times 10^4$),
* $P$ is the atmospheric pressure ($\text{kPa}$), and
* all other variables are as defined for equation 2:2.2.2.

SWAT+ solves this equation twice each day:

* **For potential evapotranspiration,** it uses a reference crop: alfalfa 40 cm tall with a fixed leaf area. The result depends on the weather, snow cover, elevation and carbon dioxide level, but not on the plants that are actually growing.
* **For maximum transpiration,** it uses the plants growing in the hydrologic response unit (HRU), with their actual height, leaf area and leaf conductance. If no plant is growing, maximum transpiration is zero.

The other terms are explained on these pages:

* Net radiation, $H_{\text{net}}$: [1:1.2.5 Daily Net Radiation](../../../../section-1-climate/chapter-1-1-energy/solar-radiation/1-1.2.5-daily-net-radiation.md)
* Latent heat of vaporization $\lambda$, slope $\Delta$, psychrometric constant $\gamma$, and vapor pressures $e^o_z$ and $e_z$: [1:2.3 Water Vapor](../../../../section-1-climate/chapter-1-2-atmospheric-water/1-2.3-water-vapor.md)
* Soil heat flux, $G$: [2:2.2.1.1](2-2.2.1.1-soil-heat-flux.md)
* Aerodynamic resistance, $r_a$: [2:2.2.1.2](2-2.2.1.2-aerodynamic-resistance.md)
* Canopy resistance, $r_c$: [2:2.2.1.3](2-2.2.1.3-canopy-resistance.md)
* The combined term $K_1 \cdot 0.622 \lambda \rho_{\text{air}} / P$, and both resistances for the reference crop: [2:2.2.1.4](2-2.2.1.4-combined-term.md)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| General Penman–Monteith equation (SWAT 2009 equation 2:2.2.1) | 2:2.2.2 | Background; the code uses the form in 2:2.2.3 |
| Potential evapotranspiration of the reference crop (SWAT 2009 equation 2:2.2.2) | 2:2.2.3 | Direct in [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L188-L189) |
| Maximum transpiration of the growing plants (SWAT 2009 equation 2:2.2.2) | 2:2.2.3 | Direct in [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L254-L256); for the upper limit, see known implementation issues below |

These calculations run when [pet](../../../../../introduction-1/basin-1/codes.bsn/pet.md) in codes.bsn is `1`. Soil heat flux is always zero, so it does not appear in the code. Both results are divided by the latent heat of vaporization to give a depth of water, and negative results are set to zero.

For the reference crop:

[`et_pot.f90#L188-L189`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L188-L189)

```fortran
           pet_day = (dlt * rn_pet + gma * rho * vpd / rv) / (xl * (dlt + gma * (1. + rc / rv)))
           pet_day = Max(0., pet_day)
```

For the growing plants, when [at least one is growing](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L191-L198):

[`et_pot.f90#L254-L256`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L254-L256)

```fortran
            ep_max = (dlt * rn + gma * rho * vpd / rv) / (xl * (dlt + gma * (1. + rc / rv)))
            if (ep_max < 0.) ep_max = 0.
            ep_max = Min(ep_max, pet_day)
```

The potential evapotranspiration is then multiplied by the HRU coefficient described in [2:2.2](../README.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $E$, $E_t$ for the reference crop | `pet_day` | Calculated |
| $E_t$ for the growing plants | `ep_max` | Calculated |
| $\lambda$ | `xl` | Calculated in [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L99) |
| $\Delta$ | `dlt` | Calculated in [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L111) |
| $\gamma$ | `gma` | Calculated in [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L102) |
| $H_{\text{net}}$ for the reference crop | `rn_pet` | Calculated in [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L154-L178) with an albedo of 0.23, or 0.8 when the snowpack holds more than 0.5 mm of water |
| $H_{\text{net}}$ for the growing plants | `rn` | Calculated in [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L160-L177) with the albedo of the HRU from [`albedo.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/albedo.f90#L20-L34) |
| $G$ | None | Assumed to be zero |
| $e^o_z$, $e_z$ | `ea`, `ed`; their difference is `vpd` | Calculated in [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L106-L108) |
| $K_1$, $\rho_{\text{air}}$, $P$ | Combined with 0.622 and $\lambda$ in `rho` | Calculated in [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L181) |
| $c_p$ | None | Used only in equation 2:2.2.2 |
| $r_a$ | `rv` | Calculated |
| $r_c$ | `rc` | Calculated |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **The limit on transpiration ignores the HRU coefficient:** [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L256) limits maximum transpiration to potential evapotranspiration before [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L280) applies the coefficient. With a coefficient below 1, maximum transpiration can be higher than the final potential evapotranspiration. With a coefficient above 1, the limit is lower than it should be (from source reading).

</details>

### Changes from SWAT 2009

* Maximum transpiration is calculated for all the plants growing together in an HRU, instead of a single crop.

### Related literature

* Allen, R. G. (1986). A Penman for all seasons. *Journal of Irrigation and Drainage Engineering*, 112(4), 348–368.
* Allen, R. G., M. E. Jensen, J. L. Wright, and R. D. Burman. (1989). Operational estimates of reference evapotranspiration. *Agronomy Journal*, 81(4), 650–662. [DOI](https://doi.org/10.2134/agronj1989.00021962008100040019x)
* Jensen, M. E., R. D. Burman, and R. G. Allen (eds.). (1990). *Evapotranspiration and Irrigation Water Requirements*. ASCE Manuals and Reports on Engineering Practice No. 70, ASCE, New York.
* Monteith, J. L. (1965). Evaporation and the environment. *Symposia of the Society for Experimental Biology*, 19, 205–234.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:2.2.1, Eqs. 2:2.2.1–2:2.2.2 (renumbered 2:2.2.2–2:2.2.3 here), pp. 126–127. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=149)
