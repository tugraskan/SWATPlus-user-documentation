# Stream Temperature

Stream temperature affects reaction rates, dissolved oxygen solubility, and aquatic habitat. Water arrives at a reach with a thermal history. Surface runoff responds to recent weather, while water that has travelled through soil or groundwater typically reflects a longer period. Once in the channel, water gains or loses heat at its surface as it travels downstream.

### Temperature of incoming water

When source waters mix, each contributes heat in proportion to its water volume and temperature. For water of uniform density and specific heat, the heat balance gives a flow-weighted temperature.

$$
T_{\text{mix}}=\frac{\sum_i Q_i T_i}{\sum_i Q_i} \qquad \text{7:1.10.1}
$$

where:

- $T_{\text{mix}}$ is the mixed temperature (°C).
- $Q_i$ and $T_i$ are the flow rate (cubic meters per second) and temperature (°C) of source $i$.

The index runs over the contributing sources. Daily volumes give the same average when all sources use the same time interval.

The component approach estimates the temperature of each source from the air temperature of the preceding days. It uses separate averaging periods for snowmelt, surface runoff, lateral soil flow, and groundwater.

$$
T_j = \frac{\lambda_j}{2n_j}\sum_{k=0}^{n_j-1}\left(T_{\text{mx},k}+T_{\text{mn},k}\right) \qquad \text{7:1.10.2}
$$

where:

- $T_j$ is the temperature of source $j$ (°C).
- $\lambda_j$ is the dimensionless lag coefficient of the source.
- $n_j$ is the length of the averaging period (days).
- $T_{\text{mx},k}$ and $T_{\text{mn},k}$ are the maximum and minimum air temperature $k$ days before the current day (°C).

Short periods preserve the effect of recent weather. Longer periods damp brief warm and cold spells. The resulting local estimate is then combined with the upstream estimate using the same mixing principle. When suitable source temperatures are unavailable, an [air-temperature regression](../../section-1-climate/chapter-1-1-energy/1-1.3-temperature/1-1.3.4-water-temperature.md) supplies the water temperature.

### Surface heat exchange during travel

Equilibrium temperature is the temperature at which net surface heat exchange would be zero under the day's weather. Absorbed shortwave radiation warms the reach, while shade reduces that input. Atmospheric longwave radiation and exchange with the air also affect the balance. The bulk heat-exchange coefficient summarizes how quickly net heat flux changes with the difference between actual and equilibrium temperature.

$$
H=K\left(T_{\text{eq}}-T\right) \qquad \text{7:1.10.3}
$$

where:

- $H$ is the net surface heat flux (watts per square meter, positive into the water).
- $K$ is the bulk heat-exchange coefficient (watts per square meter per degree Celsius).
- $T_{\text{eq}}$ is the equilibrium temperature (°C).
- $T$ is the actual water temperature (°C).

The coefficient increases with wind speed and with the average of the water and dew point temperatures.

$$
K = 4.48 + 0.05\,T + \left(\beta + 0.47\right)\left(9.2 + 0.46\,u^2\right) \qquad \text{7:1.10.4}
$$

where:

- $K$ is the bulk heat-exchange coefficient (watts per square meter per degree Celsius).
- $T$ is the actual water temperature (°C).
- $\beta$ is the slope of the saturation vapor pressure curve (mm Hg per degree Celsius).
- $u$ is the wind speed (m/s).

$$
\beta = 0.35 + 0.015\,T_{\text{m}} + 0.0012\,T_{\text{m}}^2 \qquad \text{7:1.10.5}
$$

where:

- $\beta$ is the slope of the saturation vapor pressure curve (mm Hg per degree Celsius).
- $T_{\text{m}}$ is the mean of the water temperature and the dew point temperature (°C).

The equilibrium temperature combines the dew point temperature with the absorbed radiation.

$$
T_{\text{eq}} = T_{\text{d}} + \frac{H_{\text{sr}} + H_{\text{atm}} - 305.5 - 4.48\,T_{\text{d}}}{K} \qquad \text{7:1.10.6}
$$

where:

- $T_{\text{eq}}$ is the equilibrium temperature (°C).
- $T_{\text{d}}$ is the dew point temperature (°C).
- $H_{\text{sr}}$ is the absorbed shortwave radiation (watts per square meter).
- $H_{\text{atm}}$ is the absorbed atmospheric longwave radiation (watts per square meter).
- $K$ is the bulk heat-exchange coefficient (watts per square meter per degree Celsius).

Shade reduces the solar radiation that reaches the water, and 3% of the remainder is reflected.

$$
H_{\text{sr}} = 0.97\times 11.57\,R_{\text{s}}\,(1 - f_{\text{sh}}) \qquad \text{7:1.10.7}
$$

where:

- $H_{\text{sr}}$ is the absorbed shortwave radiation (watts per square meter).
- $R_{\text{s}}$ is the daily solar radiation ($\text{MJ/m}^2$).
- $f_{\text{sh}}$ is the shaded fraction (dimensionless).

The factor of 11.57 converts megajoules per square meter per day to watts per square meter.

$$
H_{\text{atm}} = 0.96\,\varepsilon_{\text{a}}\,\sigma\,(T_{\text{air}} + 273.15)^4 \qquad \text{7:1.10.8}
$$

where:

- $H_{\text{atm}}$ is the absorbed atmospheric longwave radiation (watts per square meter).
- $\varepsilon_{\text{a}}$ is the emissivity of the atmosphere (dimensionless).
- $\sigma$ is the Stefan–Boltzmann constant ($5.67\times10^{-8}\ \text{W}\,\text{m}^{-2}\,\text{K}^{-4}$).
- $T_{\text{air}}$ is the mean daily air temperature (°C).

The emissivity increases with vapor pressure and cloud cover.

A shallow stream has less water to heat per unit surface area, and a slower passage gives the atmosphere more time to act. The dimensionless exchange factor compares travel time with the thermal response time of the water column.

$$
r=\frac{K\,\Delta t}{\rho c_p d} \qquad \text{7:1.10.9}
$$

where:

- $r$ is the dimensionless exchange factor.
- $K$ is the bulk heat-exchange coefficient (watts per square meter per degree Celsius).
- $\Delta t$ is the reach travel time (seconds).
- $\rho$ is water density (1,000 kilograms per cubic meter).
- $c_p$ is water's specific heat capacity (4,186 joules per kilogram per degree Celsius).
- $d$ is representative flow depth (meters).

With constant depth and weather, the temperature difference would decay exponentially with this factor. SWAT+ evaluates heat flux once at the initial temperature and applies that flux over the full travel time. This forward Euler step approximates the exponential response when the exchange factor is small. When the factor exceeds one, the computed temperature can cross equilibrium.

$$
T_{\text{out}} = T_{\text{mix}} + r(T_{\text{eq}} - T_{\text{mix}}) \qquad \text{7:1.10.10}
$$

where:

- $T_{\text{out}}$ is the calculated outlet temperature (°C).
- $T_{\text{mix}}$ is the mixed temperature (°C).
- $r$ is the dimensionless exchange factor.
- $T_{\text{eq}}$ is the equilibrium temperature (°C).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:1.10.1 Mixing of source waters | $T_{\text{mix}}=\frac{\sum_i Q_i T_i}{\sum_i Q_i}$ | **Modified**. Tributaries are mixed in pairs. The local components combine runoff in depth units with groundwater in cubic meters per second (suspected bug). [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L154-L176) [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L328-L355) |
| 7:1.10.2 Source temperature from lagged air temperature | $T_j = \frac{\lambda_j}{2n_j}\sum_{k=0}^{n_j-1}\left(T_{\text{mx},k}+T_{\text{mn},k}\right)$ | **SWAT+ addition**. Each mean has a floor of 0.01 °C, and the snowmelt value has a ceiling of 2.5 °C. [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L254-L324) [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L329-L332) |
| 7:1.10.3 Surface heat flux | $H=K\left(T_{\text{eq}}-T\right)$ | **Direct**. Evaluated once at the initial mixed temperature. [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L434) |
| 7:1.10.4 Bulk heat-exchange coefficient | $K = 4.48 + 0.05\,T + \left(\beta + 0.47\right)\left(9.2 + 0.46\,u^2\right)$ | **SWAT+ addition**. Uses the initial mixed temperature. [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L365-L366) |
| 7:1.10.5 Vapor pressure slope | $\beta = 0.35 + 0.015\,T_{\text{m}} + 0.0012\,T_{\text{m}}^2$ | **SWAT+ addition**. Uses the initial mixed temperature and the dew point. [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L361-L364) |
| 7:1.10.6 Equilibrium temperature | $T_{\text{eq}} = T_{\text{d}} + \frac{H_{\text{sr}} + H_{\text{atm}} - 305.5 - 4.48\,T_{\text{d}}}{K}$ | **SWAT+ addition**. Radiation and dew point terms are divided by the same coefficient. [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L403-L405) |
| 7:1.10.7 Absorbed shortwave radiation | $H_{\text{sr}} = 0.97\times 11.57\,R_{\text{s}}\,(1 - f_{\text{sh}})$ | **SWAT+ addition**. The shaded fraction is always the built-in 0.5. [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L371-L387) |
| 7:1.10.8 Atmospheric longwave radiation | $H_{\text{atm}} = 0.96\,\varepsilon_{\text{a}}\,\sigma\,(T_{\text{air}} + 273.15)^4$ | **SWAT+ addition**. The emissivity is $0.74 + 0.0065e(1+0.17C^2)$. The code sets the cloud term $C$ from the ratio of actual to maximum solar radiation, so it is largest on clear days (suspected bug). [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L389-L401) |
| 7:1.10.9 Exchange factor | $r=\frac{K\,\Delta t}{\rho c_p d}$ | **Direct**. Depth comes from a triangular section and is at least 0.1 m. [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L409-L434) |
| 7:1.10.10 Outlet temperature | $T_{\text{out}} = T_{\text{mix}} + r(T_{\text{eq}} - T_{\text{mix}})$ | **Modified**. The result has a floor of 0.001 °C. [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L434-L446) |
| Air-temperature regression | Not an equation | **Direct**. Used as a fallback inside `ch_temp`, as the first estimate in `sd_channel_control3`, and as the final value of the shared `wtemp`. [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L136) [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L341-L343) [ch_temp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L452) |

**Weather and tributary mixing — modified.** [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L106-L115) sets initial `ht1%temp` and shared `wtemp` from the air-temperature regression, calls [`cli_lapse.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_lapse.f90#L17-L35) when `lapse == 1`, and writes back the unlapsed weather record before [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L126-L146) reloads station weather. In [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L154-L176), tributary mixing pairs each `"chandeg"` inflow with the immediately preceding inflow of any type, so input order and non-channel inflows can overwrite tributary estimates:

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

**Local component mixing and upstream blending — modified.** [`channel_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/channel_data_module.f90#L169-L186) defines built-in defaults in `w_temp(0)` (averaging windows of 2, 5, 10, and 250 days, lag coefficients of `0.75`, component weights of `1`, `sf_on = 0`, and `ssff = 0.5`), which [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L187-L200) always reads instead of `temperature.cha` rows loaded by [`ch_read_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_temp.f90#L39-L56). [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L203-L324) collects routing-unit runoff depths (`q_ru_*`) and groundwater flow (`q_gw`, capped at `10` m³/s) and evaluates trailing air temperatures (`0.01` °C floor, `2.5` °C snowmelt cap). Then [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L329-L355) mixes local components (omitting groundwater when `gwflow == 1`), replaces jumps above `5` °C with the air-temperature regression, and blends `tw_local` with `tw_up` (drawn from `ht1`, which holds the outflow volume `ob(iob)%hd(1)%flo` from line 154 alongside the tributary temperature from the loop above):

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

Note that `q_ru_wyld` and `q_ru_*` are summed in depth units while `q_gw` and `ht1%flo/86400` are in cubic meters per second. The `5` °C test compares `tw_local` with `ch_out_d(ich)%temp`, the temperature held for channel output, rather than with a stored previous local estimate.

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

Because `w_temp(0)%sf_on == 0`, [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L371-L384) bypasses `shf_db` (loaded from `shade_factor.shf` by [`shade_factor_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/shade_factor_read.f90#L24-L51)) and holds `ssff = 0.5`. Absorbed shortwave radiation `h_sr` and atmospheric longwave radiation `h_atm` are computed in [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L387-L401), followed by equilibrium temperature `t_equil` in [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L403-L405):

```fortran
      ! Equilibrium temperature
      numerator = h_atm - 305.5 - 4.48 * tdx
      t_equil = tdx + h_sr / k_e + numerator / k_e                          !E: Reduced T-equilibrium approach
```

[`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L409-L429) estimates flow depth `dep_flow` (bounded to `[0.1, 2 * chd]`) from a triangular section using velocity floored at `0.01` m/s and `sd_chd(ich)` indexed by channel object `ich` rather than `sd_ch(ich)` (as resolved in [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L68-L83) from [`sd_hydsed_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_read.f90#L29-L55)), checking `wid_chan < 0.1` after dividing by `wid_chan`. Finally, [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L431-L452) evaluates the forward-Euler heat exchange, enforces the `0.001` °C lower bound, stores `tw_final`, and overwrites shared `wtemp` with the air-temperature regression:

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

Because [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L338) assigns `ob(icmd)%hd(1) = ht2` before calling `ch_temp` at [`line 357`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L357) and then overwrites `ch_out_d` from `ob(icmd)%hd(1)` at [`lines 371–372`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L371-L372), downstream reaches and `ch_out_d` receive the pre-call temperature while `ht2%temp` and `ch_stor(ich)%temp` hold `tw_final`; meanwhile [`sd_channel_output.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_output.f90#L30-L40) writes the shared scalar `wtemp` inside a separate output loop ([`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L574-L583)).

Inputs and state used on this page:

- Temperature and shade inputs: `w_temp(0)`, `shf_db`. [temperature.cha](../../../introduction-1/channels/temperature.cha/README.md) and [shade_factor.shf](../../../introduction-1/channels/shade_factor.shf/README.md) are read, but `ch_temp` uses `w_temp(0)` defaults (`sf_on = 0`, `ssff = 0.5`)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Mixed temperature $T_{\text{mix}}$ | `tw_init` | Calculated from `tw_up` (`ht1%temp`) and `tw_local` (°C) |
| Actual water temperature $T$ | `tw_init` | Initial mixed temperature used in forward-Euler step (°C) |
| Net surface heat flux $H$ | `k_e * (t_equil - tw_init)` | Implicit numerator of `t_heat_exch` (W/m²) |
| Exchange factor $r$ | `k_e / k_factor * rttime` | Calculated dimensionless ratio (with $\Delta t =$ `rttime` d) |
| Density and specific heat $\rho, c_p$ | `1000.`, `4186.` | Built-in constants (kg/m³, J kg⁻¹ °C⁻¹) |
| Representative flow depth $d$ | `dep_flow` | Triangular approximation from [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md), [dp](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md), `vc`, and `ht2%flo` via `sd_chd(ich)` (m) |
| Outlet temperature $T_{\text{out}}$ | `tw_final` | `tw_init + t_heat_exch` bounded below by `0.001` °C |
| Source flows and temperatures $Q_i$, $T_i$ | `trib1_flo`, `trib2_flo`, `q_ru_*`, `q_gw`; `trib*_temp`, `t_*` | Incoming hydrographs, routing-unit depths, and trailing air means |
| Source temperature $T_j$ (°C), coefficient $\lambda_j$, period $n_j$ (days) | `t_sno`, `t_surf`, `t_lat`, `t_gw`; `surf_lag_coef`, `lat_lag_coef`, `gw_lag_coef`; `sno_lag`, `surf_lag`, `lat_lag`, `gw_lag` | Built-in values in `w_temp(0)`; snowmelt uses the surface coefficient |
| Air temperature $T_{\text{mx},k}$, $T_{\text{mn},k}$ (°C) | `tmp(ig)%ts`, `tmp(ig)%ts2` | Station maximum and minimum temperature |
| Bulk exchange coefficient $K$, slope $\beta$, mean temperature $T_{\text{m}}$ | `k_e`, `ke_beta`, `t_md` | Computed each day |
| Wind speed $u$ (m/s), solar radiation $R_{\text{s}}$ ($\text{MJ/m}^2$) | `w%windsp`, `w%solrad` | Weather record of the channel |
| Dew point $T_{\text{d}}$ (°C) | `tdx` | Station dew point times a built-in coefficient, limited to the air temperature |
| Equilibrium temperature $T_{\text{eq}}$ (°C) | `t_equil` | Computed each day |
| Radiation $H_{\text{sr}}$, $H_{\text{atm}}$ (watts per square meter) | `h_sr`, `h_atm` | Computed each day |
| Shaded fraction $f_{\text{sh}}$ | `ssff` | Built-in 0.5 |
| Emissivity $\varepsilon_{\text{a}}$, constant $\sigma$ | `e_atm`, `5.67e-8` | Computed from vapor pressure and `cloud`; built-in |
| Mean air temperature $T_{\text{air}}$ (°C) | `w%tave` | Weather record of the channel |
| Travel time $\Delta t$ | `rttime` | Days in the code; the density term is divided by 86,400 to match |

### Changes from SWAT 2009

SWAT 2009 estimated a well-mixed stream's daily temperature with an air-temperature regression (equation 1:1.3.13). SWAT+ retains the regression as an estimate and fallback and adds lagged pathway temperatures, tributary mixing and a travel-time-dependent surface heat calculation for routed main channels.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §1:1.3.4, Eq. 1:1.3.13 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Stefan, H.G. and E.B. Preud’homme. 1993. Stream temperature estimation from air temperature. Water Resources Bulletin 29(1): 27-45.
- Ficklin, D.L., Y. Luo, I.T. Stewart, and E.P. Maurer. 2012. Development and application of a hydroclimatological stream temperature model within the Soil and Water Assessment Tool. _Water Resources Research_ 48(1):W01511. doi:10.1029/2011WR011256.
- Edinger, J.E., D.K. Brady, and J.C. Geyer. 1974. Heat exchange and transport in the environment. Report No. 14, Cooling Water Discharge Research Project (RP-49), Electric Power Research Institute Publication No. 74-049-00-3, Palo Alto, CA.
- Noa-Yarasca, E., M. Babbar-Sebens, and C. Jordan. 2023. An improved model of shade-affected stream temperature in Soil & Water Assessment Tool. _Hydrology and Earth System Sciences_ 27(3):739–759. doi:10.5194/hess-27-739-2023.
- Du, X., N.K. Shrestha, D.L. Ficklin, and J. Wang. 2018. Incorporation of the equilibrium temperature approach in a Soil and Water Assessment Tool hydroclimatological stream temperature model. _Hydrology and Earth System Sciences_ 22:2343. [DOI](https://doi.org/10.5194/hess-22-2343-2018).
- Peters, K., J. Kiesel, I. Oswald, B. Guse, E. Noa-Yarasca, J.G. Arnold, J.M. Osorio Leyton, K. Bieger, and N. Fohrer. 2025. The integration of hydrological and heat exchange processes improves stream temperature simulations in an ecohydrological model. _Hydrological Processes_ 39(4):e70059. doi:10.1002/hyp.70059.
