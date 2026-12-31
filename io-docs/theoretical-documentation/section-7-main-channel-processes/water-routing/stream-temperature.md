# Stream Temperature

Stream temperature affects reaction rates, dissolved oxygen solubility, and aquatic habitat. Water arrives at a reach with a thermal history. Surface runoff responds to recent weather, while water that has traveled through soil or groundwater typically reflects a longer period. Once in the channel, water gains or loses heat at its surface as it travels downstream.

### Temperature of incoming water

When source waters mix, each contributes heat in proportion to its water volume and temperature. For water of uniform density and specific heat, the heat balance gives a flow-weighted temperature.

$$
T_{\text{mix}}=\frac{\sum_i Q_i T_i}{\sum_i Q_i} \qquad \text{7:1.10.1}
$$

where:

- $T_{\text{mix}}$ is the mixed temperature (°C).
- $Q_i$ is the flow rate of source $i$ (cubic meters per second).
- $T_i$ is the temperature of source $i$ (°C).

The index runs over the contributing sources. Daily volumes give the same average when all sources use the same time interval.

The component approach estimates source temperatures from trailing means of daily maximum and minimum air temperature. It uses separate averaging windows for snowmelt, surface runoff, lateral soil flow and groundwater. Short windows preserve the effect of recent weather. Longer windows damp brief warm and cold spells. The resulting local estimate is then combined with the upstream estimate using the same mixing principle.

An [air-temperature regression](../../section-1-climate/chapter-1-1-energy/1-1.3-temperature/1-1.3.4-water-temperature.md) gives an estimate when suitable water-source temperatures are unavailable.

### Surface heat exchange during travel

Equilibrium temperature is the temperature at which net surface heat exchange would be zero under the day's weather. Absorbed shortwave radiation warms the reach, while shade reduces that input. Atmospheric longwave radiation and exchange with the air also affect the balance. The bulk heat-exchange coefficient summarizes how quickly net heat flux changes with the difference between actual and equilibrium temperature. It increases with water temperature and wind speed:

$$
K = 4.48 + 0.05\,T_{\text{mix}} + (\beta + 0.47)\,f(U) \qquad \text{7:1.10.2}
$$

where:

- $K$ is the bulk heat-exchange coefficient (watts per square meter per degree Celsius).
- $T_{\text{mix}}$ is the initial mixed temperature (°C).
- $\beta$ is a temperature term defined below.
- $f(U)$ is a wind function defined below.

$$
\beta = 0.35 + 0.015\,T_{\text{m}} + 0.0012\,T_{\text{m}}^2, \qquad f(U) = 9.2 + 0.46\,U^2 \qquad \text{7:1.10.3}
$$

where:

- $\beta$ is the temperature term.
- $T_{\text{m}}$ is the mean of the initial water temperature and the dew point temperature (°C).
- $f(U)$ is the wind function.
- $U$ is wind speed (meters per second).

The equilibrium temperature starts from the dew point and adds the effect of radiation:

$$
T_{\text{eq}} = T_{\text{d}} + \frac{H_{\text{sw}} + H_{\text{lw}} - 305.5 - 4.48\,T_{\text{d}}}{K} \qquad \text{7:1.10.4}
$$

where:

- $T_{\text{eq}}$ is the equilibrium temperature (°C).
- $T_{\text{d}}$ is the dew point temperature (°C).
- $H_{\text{sw}}$ is absorbed shortwave radiation after shading (watts per square meter).
- $H_{\text{lw}}$ is absorbed atmospheric longwave radiation (watts per square meter).
- $K$ is the bulk heat-exchange coefficient (watts per square meter per degree Celsius).

The net surface heat flux is then proportional to the temperature difference.

$$
H=K\left(T_{\text{eq}}-T\right) \qquad \text{7:1.10.5}
$$

where:

- $H$ is the net surface heat flux (watts per square meter, positive into the water).
- $K$ is the bulk heat-exchange coefficient (watts per square meter per degree Celsius).
- $T_{\text{eq}}$ is the equilibrium water temperature (°C).
- $T$ is the actual water temperature (°C).

A shallow stream has less water to heat per unit surface area, and a slower passage gives the atmosphere more time to act. The dimensionless exchange factor compares travel time with the thermal response time of the water column.

$$
r=\frac{K\,\Delta t}{\rho c_p d} \qquad \text{7:1.10.6}
$$

where:

- $r$ is the dimensionless exchange factor.
- $K$ is the bulk heat-exchange coefficient (watts per square meter per degree Celsius).
- $\Delta t$ is the reach travel time (seconds).
- $\rho$ is water density (1,000 kilograms per cubic meter).
- $c_p$ is water's specific heat capacity (4,186 joules per kilogram per degree Celsius).
- $d$ is representative flow depth (meters).

If depth, atmospheric conditions, and the coefficient were held constant while heat flux was evaluated continuously, the temperature difference would shrink exponentially with the exchange factor. SWAT+ instead evaluates heat flux once, at the initial temperature, and applies it over the full travel time. This forward Euler step approximates the exponential response when the exchange factor is small. When the factor exceeds one, the computed temperature can cross equilibrium.

$$
T_{\text{out}} = T_{\text{mix}} + r(T_{\text{eq}} - T_{\text{mix}}) \qquad \text{7:1.10.7}
$$

where:

- $T_{\text{out}}$ is the calculated outlet temperature (°C).
- $T_{\text{mix}}$ is the initial mixed temperature (°C).
- $T_{\text{eq}}$ is the equilibrium temperature (°C).
- $r$ is the dimensionless exchange factor.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Incoming mixing | 7:1.10.1 | Transformed. Pairwise tributary loop, lagged air-temperature source components with mixed flow and depth units, and a `5` °C day-to-day fallback. |
| Bulk heat-exchange coefficient | 7:1.10.2, 7:1.10.3 | Direct. |
| Equilibrium temperature | 7:1.10.4 | Direct form; see known implementation issues below. |
| Heat flux and exchange factor | 7:1.10.5, 7:1.10.6 | Combined into one expression with a triangular depth estimate. |
| Outlet temperature | 7:1.10.7 | Direct forward-Euler step with a `0.001` °C lower bound. |

For how the outlet temperature is used, see known implementation issues below. The in-stream water quality calculations use their own [air-temperature estimate](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L109-L113) instead.

**Weather and tributary mixing — transformed.** [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L106-L115) sets initial `ht1%temp` and shared `wtemp` from the air-temperature regression, calls [`cli_lapse.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_lapse.f90#L17-L35) when `lapse == 1`, and writes back the unlapsed weather record before [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L126-L146) reloads station weather. In [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L154-L176), tributary mixing pairs each `"chandeg"` inflow with the immediately preceding inflow of any type:

```fortran
      ht1 = ob(iob)%hd(1)
      do in = 1, ob(iob)%rcv_tot
          if (ob(iob)%obtyp_in(in) == "chandeg") then
              ! hin_d is allocated 1..rcv_tot, so the first inflow (in = 1) has no previous
              ! hydrograph: reading hin_d(0) is out of bounds
              if (in > 1) then
                trib1_temp = ob(iob)%hin_d(in-1)%temp
                trib1_flo = ob(iob)%hin_d(in-1)%flo/86400
              else
                trib1_temp = 0.
                trib1_flo = 0.
              end if
              trib2_temp = ob(iob)%hin_d(in)%temp
              trib2_flo = ob(iob)%hin_d(in)%flo/86400
              trib_flo = trib1_flo + trib2_flo
              if (trib_flo < 1e-6) then             ! if it has tributaries but the flows are 0, estimate from old equation (to avoid division by 0)
                  ht1%temp = 5.0 + 0.75 * w%tave
              else
                  ht1%temp = (trib1_temp * trib1_flo + trib2_temp * trib2_flo) / trib_flo
              end if
          else                  ! if it does not have any tributaries, also use old equation to avoid 0
              ht1%temp = 5.0 + 0.75 * w%tave
          end if
```

**Local component mixing and upstream blending — transformed.** [`channel_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/channel_data_module.f90#L169-L186) defines built-in defaults in `w_temp(0)` (averaging windows of 2, 5, 10, and 250 days, lag coefficients of `0.75`, component weights of `1`, `sf_on = 0`, and `ssff = 0.5`), which [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L187-L200) always reads instead of `temperature.cha` rows loaded by [`ch_read_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_temp.f90#L39-L56). [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L203-L324) collects routing-unit runoff depths (`q_ru_*`) and groundwater flow (`q_gw`, capped at `10` m³/s) and evaluates trailing air temperatures (`0.01` °C floor, `2.5` °C snowmelt cap). Then [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L329-L355) mixes local components (omitting groundwater when `gwflow == 1`), replaces jumps above `5` °C with the air-temperature regression, and blends `tw_local` with `tw_up` (drawn from `ht1`, which holds the outflow volume `ob(iob)%hd(1)%flo` from line 154 alongside the tributary temperature from the loop above):

```fortran
      sno_contr = sno_coef * (surf_lag_coef * t_sno) * q_ru_sno
      gw_contr = gw_coef * (gw_lag_coef * t_gw) * q_gw
      lat_contr = sur_lat_coef  * (lat_lag_coef * t_lat) * q_ru_lat
      surf_contr = sur_lat_coef * (surf_lag_coef * t_surf) * q_ru_surf

    !  mixing of components
      if(bsn_cc%gwflow == 1) then !groundwater contribution handled in gwflow subroutines
          tw_local = (sno_contr + lat_contr + surf_contr) / q_ru_wyld
      else
          tw_local = (sno_contr + gw_contr + lat_contr + surf_contr) / q_ru_wyld
      endif

      if (abs(tw_local - tw_local_prev) > 5) then           ! difference of tmp between two days cannot be larger than 5 degrees - plausibility check for high peaks presumably resulting from routing errors
          tw_local = 5.0 + 0.75 * w%tave
      end if

  900 continue
      ! ----------------- initial water temperature of upstream channel------------------

      tw_up = ht1%temp
      if (ht1%flo/86400 > 1e-6) then            !error if channel flow is 0
          ! initial stream temperature if there is flow
          tw_init = (tw_up * (ht1%flo/86400) + (tw_local * q_ru_wyld)) / ((ht1%flo/86400)+q_ru_wyld)
      else
          ! if no flow from upstream, tw_init comes only from mixing in step 1
          tw_init = tw_local
      end if
```

The local mixing differs from Ficklin et al. (2012), who apply the air-temperature lag coefficient to surface runoff and lateral flow and treat snowmelt and groundwater temperatures separately. The code applies a coefficient to a lagged air temperature for all four pathways, as in Peters et al. (2025). It does not apply the lower limit of 0.01 °C that Peters et al. place on the local temperature before upstream mixing.

**Surface heat exchange and outlet temperature — direct forward-Euler step with `0.001` °C floor.** [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L361-L366) computes the bulk heat-exchange coefficient `k_e`:

```fortran
      tdx_cal = w%dewpt * w_temp(0)%hex_coef1 !calibrated dew point temperature
      tdx = amin1(tdx_cal, t_air)   !get tdx out of SWAT
      t_md = (tw_init + tdx) / 2.
      ke_beta = 0.35 + 0.015 * t_md + 0.0012 * (t_md**2)
      f_wind = 9.2 + 0.46 * (w%windsp**2)              ! These coefficients might vary. See Figure 2.4.1 in Edinger et al. 1974
      k_e = 4.48 + 0.05 * tw_init + (ke_beta + 0.47) * f_wind
```

The dew point is multiplied by `hex_coef1` (`0.75`) and capped at air temperature. The weather routine computes it from [fractional relative humidity](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L137-L138).

The longwave term uses a [cloud factor](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L393-L401):

```fortran
      ! cloud cover factor equation 2.2.19 SWAT manual
      if (w%solradmx < 1.e-4) then
          cloud = 0.
      else
          cloud = 0.9 * (w%solrad / w%solradmx) + 0.1
      end if

      e_atm = 0.74 + 0.0065 * e_a * (1. + 0.17 * cloud**2)                  ! Get the emissivity of the atmosphere
      h_atm = 0.96 * e_atm * 5.67e-8 * (w%tave + 273.15)**4                 ! Atmospheric radiation (Long wave radiation)
```

Because `w_temp(0)%sf_on == 0`, [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L371-L384) bypasses `shf_db` (loaded from `shade_factor.shf` by [`shade_factor_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/shade_factor_read.f90#L24-L51)) and holds `ssff = 0.5`. Absorbed shortwave radiation `h_sr` and atmospheric longwave radiation `h_atm` are computed in [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L387-L401), followed by equilibrium temperature `t_equil` in [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L403-L405):

```fortran
      ! Equilibrium temperature
      numerator = h_atm - 305.5 - 4.48 * tdx
      t_equil = tdx + h_sr / k_e + numerator / k_e                          !E: Reduced T-equilibrium approach
```

[`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L409-L429) estimates flow depth `dep_flow` (bounded to `[0.1, 2 * chd]`) from a triangular section using velocity floored at `0.01` m/s (as resolved in [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L68-L83) from [`sd_hydsed_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_read.f90#L29-L55)). Finally, [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L431-L452) evaluates the forward-Euler heat exchange, enforces the `0.001` °C lower bound, stores `tw_final`, and overwrites shared `wtemp` with the air-temperature regression:

```fortran
      rttime = sd_ch_vel(ich)%rttime / 24   !routing time in days

      k_factor = 1000. * 4186. * dep_flow / 86400       ! E: Density*Spec_heat_water*water_depth / time_convers
      t_heat_exch = k_e * (t_equil - tw_init) / k_factor * rttime

      ! =========================================================
      !  Step 6. Final output
      ! =========================================================

      ! final new stream temperature
      tw_final = tw_init + t_heat_exch

      !prevent negative temperatures
      if (tw_final < 0.001) then
          tw_final  = 0.001
      end if

      ! Final stream temperature saving to variables
      ht2%temp = tw_final                          ! set stream temperature of flo out
      ch_stor(ich)%temp = tw_final
      ch_out_d(ich)%temp = tw_final                ! for writing the output in channel_sd_day
      wtemp = 5.0 + 0.75 * wst(iwst)%weat%tave     ! this writes the last column in channel_sd_day
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $T_{\text{mix}}$ | `tw_init` | Calculated from `tw_up` (`ht1%temp`) and `tw_local` (°C) |
| $Q_i$, $T_i$ | `trib1_flo`, `trib2_flo`, `q_ru_*`, `q_gw`, `trib*_temp`, `t_*` | Incoming `hin_d`, routing-unit depths, and trailing air means |
| $K$ | `k_e` | Calculated (W m⁻² °C⁻¹) |
| $\beta$, $T_{\text{m}}$ | `ke_beta`, `t_md` | Calculated |
| $f(U)$, $U$ | `f_wind`, `w%windsp` | Weather wind speed (m/s) |
| $T_{\text{d}}$ | `tdx` | Dew point times `w_temp(0)%hex_coef1`, capped at air temperature |
| $H_{\text{sw}}$ | `h_sr` | Daily solar radiation and shade factor |
| $H_{\text{lw}}$ | `h_atm` | Air temperature, humidity, and cloud factor |
| $T_{\text{eq}}$ | `t_equil` | Calculated (°C) |
| $H$ | `k_e * (t_equil - tw_init)` | Numerator of `t_heat_exch` (W/m²) |
| $T$ | `tw_init` | Initial mixed temperature |
| $r$ | `k_e / k_factor * rttime` | Calculated dimensionless ratio |
| $\Delta t$ | `sd_ch_vel(ich)%rttime / 24` | Travel time in days ([Flow Rate and Velocity](flow-rate-and-velocity.md)) |
| $\rho$, $c_p$ | `1000.`, `4186.` | Built-in constants |
| $d$ | `dep_flow` | Triangular estimate from [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md), [dp](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md), velocity, and outflow (m) |
| $T_{\text{out}}$ | `tw_final` | Bounded below by `0.001` °C |

The files [temperature.cha](../../../introduction-1/channels/temperature.cha/README.md) and [shade\_factor.shf](../../../introduction-1/channels/shade_factor.shf/README.md) are read, but the temperature routine uses built-in defaults (`sf_on = 0`, `ssff = 0.5`).

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (5)</summary>

* **Outlet temperature is not passed downstream:** [`sd_channel_control3.f90#L338`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L338) copies the outflow before [`sd_channel_control3.f90#L357`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L357) calls the temperature routine, so downstream reaches and channel output get the earlier temperature, and the routine then overwrites the shared water temperature with the air-temperature estimate ([`ch_temp.f90#L449-L452`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L449-L452)) (confirmed by run).
* **Tributary mixing depends on input order:** [`ch_temp.f90#L155-L176`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L155-L176) pairs each channel inflow with the inflow before it, so non-channel inflows can overwrite tributary estimates (from source reading).
* **Mixed units in the source mix:** [`ch_temp.f90#L203-L324`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L203-L324) adds routing-unit water as depths and groundwater and channel flow in m³/s; the 5 °C jump test compares with the temperature held for output rather than a previous local estimate (from source reading).
* **Clear days are treated like overcast days:** The cloud factor in [`ch_temp.f90#L393-L401`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L393-L401) equals 1 on a clear day in an expression where a larger value means more cloud (from source reading).
* **Wrong channel record for depth:** [`ch_temp.f90#L412-L424`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L412-L424) reads the hydraulic table with the channel object number and checks the minimum width after dividing by it (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 used only the air-temperature regression. SWAT+ keeps it as an estimate and fallback.
- SWAT+ adds source-water temperatures from lagged air temperature and mixing with tributaries.
- SWAT+ adds a surface heat calculation over the reach travel time.

### Related literature

- Du, X., N. K. Shrestha, D. L. Ficklin, and J. Wang. (2018). Incorporation of the equilibrium temperature approach in a Soil and Water Assessment Tool hydroclimatological stream temperature model. *Hydrology and Earth System Sciences* 22:2343. [DOI](https://doi.org/10.5194/hess-22-2343-2018)
- Edinger, J. E., D. K. Brady, and J. C. Geyer. (1974). *Heat Exchange and Transport in the Environment*. Report No. 14, Electric Power Research Institute Publication No. 74-049-00-3.
- Ficklin, D. L., Y. Luo, I. T. Stewart, and E. P. Maurer. (2012). Development and application of a hydroclimatological stream temperature model within the Soil and Water Assessment Tool. *Water Resources Research* 48(1):W01511. [DOI](https://doi.org/10.1029/2011WR011256)
- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 1:1.3.4, equation 1:1.3.13, p. 45. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=67)
- Noa-Yarasca, E., M. Babbar-Sebens, and C. Jordan. (2023). An improved model of shade-affected stream temperature in Soil & Water Assessment Tool. *Hydrology and Earth System Sciences* 27(3):739–759. [DOI](https://doi.org/10.5194/hess-27-739-2023)
- Peters, K., J. Kiesel, I. Oswald, B. Guse, E. Noa-Yarasca, J. G. Arnold, J. M. Osorio Leyton, K. Bieger, and N. Fohrer. (2025). The integration of hydrological and heat exchange processes improves stream temperature simulations in an ecohydrological model. *Hydrological Processes* 39(4):e70059. [DOI](https://doi.org/10.1002/hyp.70059)
- Stefan, H. G., and E. B. Preud'homme. (1993). Stream temperature estimation from air temperature. *Water Resources Bulletin* 29(1):27–45.
