# 2:2.2.1 Penman-Monteith Method

The Penman–Monteith equation combines components that account for energy needed to sustain evaporation, the strength of the mechanism required to remove the water vapor, and aerodynamic and surface resistance terms. The Penman–Monteith equation is:

$$\lambda E = \frac{\Delta (H_{\text{net}} - G) + \rho_{\text{air}} c_p (e^o_z - e_z) / r_a}{\Delta + \gamma (1 + r_c / r_a)} \qquad \text{2:2.2.2}$$

where:

* $\lambda E$ is the latent heat flux density ($\text{MJ m}^{-2}\text{ d}^{-1}$),
* $E$ is the depth rate evaporation ($\text{mm d}^{-1}$),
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
* $K_1$ is a dimension coefficient needed to ensure the two terms in the numerator have the same units (for $u_z$ in $\text{m s}^{-1}$, $K_1 = 8.64 \times 10^4$),
* $P$ is the atmospheric pressure ($\text{kPa}$), and
* all other variables are as defined for equation 2:2.2.2.

The calculation of net radiation, $H_{\text{net}}$, is reviewed in [Chapter 1:1](../../../../section-1-climate/chapter-1-1-energy/solar-radiation/1-1.2.5-daily-net-radiation.md). The calculations for the latent heat of vaporization, $\lambda$, the slope of the saturation vapor pressure–temperature curve, $\Delta$, the psychrometric constant, $\gamma$, and the saturation and actual vapor pressure, $e^o_z$ and $e_z$, are reviewed in [Chapter 1:2](../../../../section-1-climate/chapter-1-2-atmospheric-water/1-2.3-water-vapor.md). The remaining terms are the soil heat flux, $G$ ([Section 2:2.2.1.1](2-2.2.1.1-soil-heat-flux.md)), the combined term $K_1 \cdot 0.622 \lambda \rho_{\text{air}} / P$ ([Section 2:2.2.1.4](2-2.2.1.4-combined-term.md)), the aerodynamic resistance, $r_a$ ([Section 2:2.2.1.2](2-2.2.1.2-aerodynamic-resistance.md)), and the canopy resistance, $r_c$ ([Section 2:2.2.1.3](2-2.2.1.3-canopy-resistance.md)).

See **Source Code Implementation** below for SWAT+ input parameter mappings, numerical bounds, and current implementation notes.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| General Penman–Monteith energy balance | 2:2.2.2 | Conceptual form; code evaluates the volumetric-heat-capacity form in 2:2.2.3. |
| Reference PET and maximum transpiration | 2:2.2.3 | Direct with $G = 0$, non-negative floors `Max(0., pet_day)` and `if (ep_max < 0.) ep_max = 0.`, and `ep_max = Min(ep_max, pet_day)` before `pet_co` scaling. Evaluated once with `rn_pet` for reference alfalfa (`pet_day`, [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L188-L189)) and once with `rn` for the HRU plant community (`ep_max`, [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L254-L256)). |

In [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L150-L257) (`case (1)` when `bsn_cc%pet == 1`), SWAT+ evaluates equation 2:2.2.3 twice with $G = 0$ ([2:2.2.1.1](2-2.2.1.1-soil-heat-flux.md)):

1. **Reference potential evapotranspiration (`pet_day`, [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L153-L189)):** uses a fixed reference-alfalfa surface (albedo `0.23` when `sno_mm <= 0.5` or `0.8` when `sno_mm > 0.5` for `rn_pet` in [1:1.2.5](../../../../section-1-climate/chapter-1-1-energy/solar-radiation/1-1.2.5-daily-net-radiation.md); 40 cm canopy height giving `rv` and `rc` in [2:2.2.1.4](2-2.2.1.4-combined-term.md)), floored at `0`.
2. **Maximum plant transpiration (`ep_max`, [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L191-L257)):** set to `0` if no plant in the community is growing (`igrocom <= 0`); otherwise uses daily HRU albedo `albday` ([`albedo.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/albedo.f90#L20-L34)) for `rn`, actual maximum community canopy height `pcom(j)%cht_mx` for `rv` ([2:2.2.1.2](2-2.2.1.2-aerodynamic-resistance.md)), and VPD- and $\text{CO}_{2}$-adjusted stomatal conductance and community `lai_sum` for `rc` ([2:2.2.1.3](2-2.2.1.3-canopy-resistance.md)).

**`ep_max` cap before `pet_co` scaling:** Based on source reading, on [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L256), `ep_max` is capped at the unscaled `pet_day` (`ep_max = Min(ep_max, pet_day)`) **before** `pet_day` is multiplied by `hru(j)%hyd%pet_co` on [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L280) ([2:2.2](../README.md)). When `pet_co < 1`, `ep_max` can exceed the scaled `pet_day` (and later drive `pet_day - ep_max < 0` in [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L152)); when `pet_co > 1`, `ep_max` remains capped at the unscaled `pet_day`.

The combination assembly expressions at [`et_pot.f90#L188`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L188) and [`et_pot.f90#L254`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L254) are shown in [2:2.2.1.1](2-2.2.1.1-soil-heat-flux.md), while `rho` (`#L181`), wind adjustment (`#L183-L186`, `#L201-L206`), canopy aerodynamic resistance (`#L208-L230`), and canopy resistance (`#L235-L251`) are detailed in [1:3.6a](../../../../section-1-climate/chapter-1-3-weather-generator/1-3.6a-measured-wind-speed.md) and 2:2.2.1.2–2:2.2.1.4. Reference-crop non-negative flooring and the active-community guard for `ep_max` in [`et_pot.f90#L189-L198`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L189-L198):

```fortran
           pet_day = Max(0., pet_day)

        !! maximum plant ET
          igrocom = 0
          do ipl = 1, pcom(j)%npl
            if (pcom(j)%plcur(ipl)%gro == "y") igrocom = 1
          end do
          if (igrocom <= 0) then
            ep_max = 0.0
          else
```

Post-evaluation floor and unscaled-`pet_day` cap on `ep_max` in [`et_pot.f90#L255-L257`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L255-L257):

```fortran
            if (ep_max < 0.) ep_max = 0.
            ep_max = Min(ep_max, pet_day)
          end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\lambda$, $\Delta$, $\gamma$ | `xl`, `dlt`, `gma` | Computed in [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L99-L111) ([1:2.3](../../../../section-1-climate/chapter-1-2-atmospheric-water/1-2.3-water-vapor.md)) |
| $e^o_z - e_z$ | `vpd` (`ea - ed`) | Daily vapor pressure deficit (`kPa`), [`et_pot.f90#L106-L108`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L106-L108) ([1:2.3](../../../../section-1-climate/chapter-1-2-atmospheric-water/1-2.3-water-vapor.md)) |
| $H_{\text{net}}$ | `rn_pet`, `rn` | Daily net radiation (`MJ m^-2 d^-1`, [`et_pot.f90#L153-L178`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L153-L178); [1:1.2.5](../../../../section-1-climate/chapter-1-1-energy/solar-radiation/1-1.2.5-daily-net-radiation.md)); `rn` uses [alb](../../../../../introduction-1/soils/soils.sol/alb.md) in `soils.sol` via [`albedo.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/albedo.f90#L20-L34) |
| $G$ | No code variable (`0.` implicit) | Omitted from `rn_pet` and `rn` ([2:2.2.1.1](2-2.2.1.1-soil-heat-flux.md)) |
| $K_1 \cdot 0.622 \lambda \rho_{\text{air}} / P$ | `rho` (`1710. - 6.85 * w%tave`) | Combined volumetric heat-capacity factor (`MJ m^-3 kPa^-1`; absorbs $c_p$, $K_1$, and $P$; [2:2.2.1.4](2-2.2.1.4-combined-term.md)) |
| $r_a$ | `rv` | Aerodynamic resistance (`s m^-1`), reference alfalfa ([2:2.2.1.4](2-2.2.1.4-combined-term.md)) and plant community ([2:2.2.1.2](2-2.2.1.2-aerodynamic-resistance.md)) |
| $r_c$ | `rc` | Canopy resistance (`s m^-1`), reference alfalfa ([2:2.2.1.4](2-2.2.1.4-combined-term.md)) and plant community ([2:2.2.1.3](2-2.2.1.3-canopy-resistance.md)) |
| $E$ / $E_o$ | `pet_day` | Calculated reference-crop PET (`mm d^-1`, scaled post-selection by `hru(j)%hyd%pet_co`; [2:2.2](../README.md)) |
| $E_t$ | `ep_max` | Calculated maximum plant transpiration (`mm d^-1`, capped at unscaled `pet_day`) |

### Changes from SWAT 2009

* Evaluates `ep_max` over an active multi-plant community (`pcom(j)`) instead of a single HRU crop (`igro(j)`).
* Caps `ep_max` at unscaled `pet_day` prior to multiplying `pet_day` by the HRU PET coefficient `pet_co`.
* Raises the default atmospheric $\text{CO}_{2}$ concentration to `400 ppm` ([`basin_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_module.f90#L131), [`basin_prm_default.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L51)).

### Related literature

* Allen, R. G. (1986). A Penman for all seasons. *Journal of Irrigation and Drainage Engineering*, 112(4), 348–368.
* Allen, R. G., M. E. Jensen, J. L. Wright, and R. D. Burman. (1989). Operational estimates of reference evapotranspiration. *Agronomy Journal*, 81(4), 650–662. [DOI](https://doi.org/10.2134/agronj1989.00021962008100040019x)
* Jensen, M. E., R. D. Burman, and R. G. Allen (eds.). (1990). *Evapotranspiration and Irrigation Water Requirements*. ASCE Manuals and Reports on Engineering Practice No. 70, ASCE, New York.
* Monteith, J. L. (1965). Evaporation and the environment. *Symposia of the Society for Experimental Biology*, 19, 205–234.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:2.2.1, Eqs. 2:2.2.1–2:2.2.2 (renumbered 2:2.2.2–2:2.2.3 here), pp. 126–127. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=149)
