# 2:2.2.1 Penman-Monteith Method

The Penman-Monteith equation combines components that account for energy needed to sustain evaporation, the strength of the mechanism required to remove the water vapor and aerodynamic and surface resistance terms. The Penman-Monteith equation is:

$$\lambda E = \frac{\Delta (H_{\text{net}} - G) + \rho_{\text{air}} c_p (e^o_z - e_z) / r_a}{\Delta + \gamma (1 + r_c / r_a)}$$                                                                                                                     2:2.2.1

where:

* $\lambda E$ is the latent heat flux density (`MJ m^-2 d^-1`),
* $E$ is the depth rate evaporation (`mm d^-1`),
* $\Delta$ is the slope of the saturation vapor pressure–temperature curve, $de/dT$ (`kPa °C^-1`),
* $H_{\text{net}}$ is the net radiation (`MJ m^-2 d^-1`),
* $G$ is the heat flux density to the ground (`MJ m^-2 d^-1`),
* $\rho_{\text{air}}$ is the air density (`kg m^-3`),
* $c_p$ is the specific heat at constant pressure (`MJ kg^-1 °C^-1`),
* $e^o_z$ is the saturation vapor pressure of air at height $z$ (`kPa`),
* $e_z$ is the water vapor pressure of air at height $z$ (`kPa`),
* $\gamma$ is the psychrometric constant (`kPa °C^-1`),
* $r_c$ is the plant canopy resistance (`s m^-1`), and
* $r_a$ is the diffusion resistance of the air layer (aerodynamic resistance) (`s m^-1`).

For well-watered plants under neutral atmospheric stability and assuming logarithmic wind profiles, the Penman-Monteith equation may be written (Jensen et al., 1990):

$$\lambda E_t = \frac{\Delta (H_{\text{net}} - G) + \gamma \cdot K_1 (0.622 \lambda \rho_{\text{air}} / P) (e^o_z - e_z) / r_a}{\Delta + \gamma (1 + r_c / r_a)}$$                                                                                         2:2.2.2

where:

* $\lambda$ is the latent heat of vaporization (`MJ kg^-1`),
* $E_t$ is the maximum transpiration rate (`mm d^-1`),
* $K_1$ is a dimension coefficient needed to ensure the two terms in the numerator have the same units (for $u_z$ in `m s^-1`, $K_1 = 8.64 \times 10^4$),
* $P$ is the atmospheric pressure (`kPa`), and
* all other variables are as defined for equation 2:2.2.1.

The calculation of net radiation, $H_{\text{net}}$, is reviewed in Chapter 1:1. The calculations for the latent heat of vaporization, $\lambda$, the slope of the saturation vapor pressure–temperature curve, $\Delta$, the psychrometric constant, $\gamma$, and the saturation and actual vapor pressure, $e^o_z$ and $e_z$, are reviewed in Chapter 1:2. The remaining terms are the soil heat flux, $G$, the combined term $K_1 \cdot 0.622 \lambda \rho_{\text{air}} / P$, the aerodynamic resistance, $r_a$, and the canopy resistance, $r_c$.

See **Source Code Implementation** below for SWAT+ input parameter mappings, numerical bounds, and current implementation notes.

### Source Code Implementation

In [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L150-L257) (`case (1)` when `bsn_cc%pet == 1`), SWAT+ evaluates equation 2:2.2.2 twice with $G = 0$:

1. **Reference potential evapotranspiration (`pet_day`, [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L153-L189)):** uses a fixed reference-alfalfa surface (albedo `0.23` when `sno_mm <= 0.5` or `0.8` when `sno_mm > 0.5` for `rn_pet`; 40 cm canopy height giving `rv` and `rc`; see Section 2:2.2.1.4), floored at `0`.
2. **Maximum plant transpiration (`ep_max`, [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L191-L257)):** set to `0` if no plant in the community is growing (`igrocom <= 0`); otherwise uses daily HRU albedo `albday` ([`albedo.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/albedo.f90#L20-L34)) for `rn`, actual maximum community canopy height `pcom(j)%cht_mx` for `rv`, and VPD- and $\text{CO}_{2}$-adjusted stomatal conductance and community `lai_sum` for `rc`.

**Suspected source defect in `43ce5456`.** On [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L256), `ep_max` is capped at the unscaled `pet_day` (`ep_max = Min(ep_max, pet_day)`) **before** `pet_day` is multiplied by `hru(j)%hyd%pet_co` on [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L280). When `pet_co < 1`, `ep_max` can exceed the scaled `pet_day` (and later drive `pet_day - ep_max < 0` in `et_act.f90#L152`); when `pet_co > 1`, `ep_max` remains capped at the unscaled `pet_day` (a suspected source bug in `43ce5456`, logged in `MODEL_ISSUES.md`, rather than intended scaling behavior).

| Equation | Relationship to current SWAT+ code |
| --- | --- |
| 2:2.2.1 | Conceptual form; code evaluates the volumetric-heat-capacity form in 2:2.2.2. |
| 2:2.2.2 | Direct with $G = 0$, non-negative floor `Max(0., ...)`, and `ep_max = Min(ep_max, pet_day)` before `pet_co` scaling. Evaluated once with `rn_pet` for reference alfalfa (`pet_day`) and once with `rn` for the HRU plant community (`ep_max`). |

From [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L186-L189) (reference `pet_day`) and [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L253-L257) (canopy `ep_max`):

```fortran
           rv = 114. / (w%windsp * (170./1000.)**0.2)
           rc = 49. / (1.4 - 0.4 * co2y(time%yrs) / 330.)
           pet_day = (dlt * rn_pet + gma * rho * vpd / rv) / (xl * (dlt + gma * (1. + rc / rv)))
           pet_day = Max(0., pet_day)
```

```fortran
            !! calculate maximum plant ET
            ep_max = (dlt * rn + gma * rho * vpd / rv) / (xl * (dlt + gma * (1. + rc / rv)))
            if (ep_max < 0.) ep_max = 0.
            ep_max = Min(ep_max, pet_day)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| PET method selector | `bsn_cc%pet` | [`pet` in `codes.bsn`](../../../../../introduction-1/basin-1/codes.bsn/pet.md) (`1` = Penman–Monteith) |
| HRU PET multiplier | `hru(j)%hyd%pet_co` | [`harg_pet` (`pet_co`) in `hydrology.hyd`](../../../../../introduction-1/hydrology/hydrology.hyd/harg_pet.md) |
| Moist soil albedo (for `albday` -> `rn`) | `soil(j)%ly(1)%alb` | [`alb` in `soils.sol`](../../../../../introduction-1/soils/soils.sol/alb.md) |
| $E_o$ / $E_t$ | `pet_day`, `ep_max` | Calculated reference PET and maximum transpiration (`mm d^-1`) |

### Related literature

* Monteith (1965), Jensen et al. (1990) — *Inherited from SWAT 2009* (cited in the [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf); not independently opened).
* Non-negative floors (`Max(0., pet_day)` and `if (ep_max < 0.) ep_max = 0.`) and `ep_max = Min(ep_max, pet_day)` — *Code-only safeguard*.
