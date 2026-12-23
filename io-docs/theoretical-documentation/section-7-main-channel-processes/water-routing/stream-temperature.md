# Stream Temperature

Stream temperature affects reaction rates, dissolved oxygen solubility, and aquatic habitat. Water arrives at a reach with a thermal history. Surface runoff responds to recent weather, while water that has travelled through soil or groundwater typically reflects a longer period. Once in the channel, water gains or loses heat at its surface as it travels downstream.

### Temperature of incoming water

When source waters mix, each contributes heat in proportion to its water volume and temperature. For water of uniform density and specific heat, the heat balance gives a flow-weighted temperature.

$$
T_{\text{mix}}=\frac{\sum_i Q_i T_i}{\sum_i Q_i} \qquad \text{7:1.10.1}
$$

where $T_{\text{mix}}$ is the mixed temperature (°C), and $Q_i$ and $T_i$ are the flow rate (cubic metres per second) and temperature (°C) of source $i$. The index runs over the contributing sources. Daily volumes give the same average when all sources use the same time interval.

The component approach estimates source temperatures from trailing means of daily maximum and minimum air temperature. It uses separate averaging windows for snowmelt, surface runoff, lateral soil flow and groundwater. Short windows preserve the effect of recent weather. Longer windows damp brief warm and cold spells. The resulting local estimate is then combined with the upstream estimate using the same mixing principle.

An empirical estimate is available when suitable water-source temperatures are unavailable.

$$
T_{\text{reg}} = 5.0 + 0.75\, T_{\text{air}} \qquad \text{1:1.3.13}
$$

where $T_{\text{reg}}$ is the empirical water temperature (°C) and $T_{\text{air}}$ is mean daily air temperature (°C). The intercept is 5.0 °C and the slope is dimensionless.

### Surface heat exchange during travel

Equilibrium temperature is the temperature at which net surface heat exchange would be zero under the day's weather. Absorbed shortwave radiation warms the reach, while shade reduces that input. Atmospheric longwave radiation and exchange with the air also affect the balance. The bulk heat-exchange coefficient summarizes how quickly net heat flux changes with the difference between actual and equilibrium temperature.

$$
H=K\left(T_{\text{eq}}-T\right) \qquad \text{7:1.10.2}
$$

where $H$ is the net surface heat flux (watts per square metre, positive into the water), $K$ is the bulk heat-exchange coefficient (watts per square metre per degree Celsius), and $T_{\text{eq}}$ and $T$ are equilibrium and actual water temperature (°C).

A shallow stream has less water to heat per unit surface area, and a slower passage gives the atmosphere more time to act. The dimensionless exchange factor compares travel time with the thermal response time of the water column.

$$
r=\frac{K\,\Delta t}{\rho c_p d} \qquad \text{7:1.10.3}
$$

where:
- $r$ is the dimensionless exchange factor
- $K$ is the bulk heat-exchange coefficient (watts per square metre per degree Celsius)
- $\Delta t$ is the reach travel time (seconds)
- $\rho$ is water density (1,000 kilograms per cubic metre)
- $c_p$ is water's specific heat capacity (4,186 joules per kilogram per degree Celsius)
- $d$ is representative flow depth (metres)

If depth, atmospheric conditions and the coefficient are held constant while evaluating heat flux continuously, the fraction of the initial temperature difference removed is exponential.

$$
T_{\text{exact}}=T_{\text{mix}}+(T_{\text{eq}}-T_{\text{mix}})\bigl(1-\exp(-r)\bigr) \qquad \text{7:1.10.4}
$$

where $T_{\text{exact}}$ is the analytical outlet temperature (°C), $T_{\text{mix}}$ is the initial mixed temperature (°C), $T_{\text{eq}}$ is the equilibrium temperature (°C), and $r$ is the dimensionless exchange factor.

SWAT+ evaluates heat flux once at the initial temperature and applies that flux over the full travel time. This forward Euler step approximates the exponential response when the exchange factor is small. When the factor exceeds one, the computed temperature can cross equilibrium.

$$
T_{\text{out}} = T_{\text{mix}} + r(T_{\text{eq}} - T_{\text{mix}}) \qquad \text{7:1.10.5}
$$

where $T_{\text{out}}$ is the calculated outlet temperature (°C), $T_{\text{mix}}$ is the initial mixed temperature (°C), $T_{\text{eq}}$ is the equilibrium temperature (°C), and $r$ is the dimensionless exchange factor.

### Source Code Implementation

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| 7:1.10.1 Incoming mixing $T_{\text{mix}}$ | Transformed. Pairwise tributary loop, lagged air-temperature source components with mixed flow/depth units, and a `5` °C day-to-day fallback. |
| 1:1.3.13 Air-temperature regression $T_{\text{reg}}$ | Direct fallback inside `ch_temp`, initial scalar assignment in `sd_channel_control3`, and final overwrite of shared `wtemp`. |
| 7:1.10.2–7:1.10.5 Surface heat flux $H$, exchange factor $r$, and outlet temperature $T_{\text{out}}$ | Direct forward-Euler step in `ch_temp` using `w_temp(0)` defaults, triangular depth approximation, and a `0.001` °C lower bound; analytical $T_{\text{exact}}$ is not evaluated. |

**Weather and tributary mixing — transformed.** [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L106-L115) sets initial `ht1%temp` and shared `wtemp` from equation 1:1.3.13, calls [`cli_lapse.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_lapse.f90#L17-L35) when `lapse == 1`, and writes back the unlapsed weather record before [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L126-L146) reloads station weather. In [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L154-L176), tributary mixing pairs each `"chandeg"` inflow with the immediately preceding inflow of any type, so input order and non-channel inflows can overwrite tributary estimates:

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

**Local component mixing and upstream blending — transformed.** [`channel_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/channel_data_module.f90#L169-L186) defines built-in defaults in `w_temp(0)` (averaging windows of 2, 5, 10, and 250 days, lag coefficients of `0.75`, component weights of `1`, `sf_on = 0`, and `ssff = 0.5`), which [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L187-L200) always reads instead of `temperature.cha` rows loaded by [`ch_read_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_temp.f90#L39-L56). [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L203-L324) collects routing-unit runoff depths (`q_ru_*`) and groundwater flow (`q_gw`, capped at `10` m³/s) and evaluates trailing air temperatures (`0.01` °C floor, `2.5` °C snowmelt cap). Then [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L329-L355) mixes local components (omitting groundwater when `gwflow == 1`), replaces jumps above `5` °C with equation 1:1.3.13, and blends `tw_local` with `tw_up` (drawn from `ht1`, which holds the outflow volume `ob(iob)%hd(1)%flo` from line 154 alongside the tributary temperature from the loop above):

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

Note that `q_ru_wyld` and `q_ru_*` are summed in depth units while `q_gw` and `ht1%flo/86400` are in cubic metres per second. The `5` °C test compares `tw_local` with `ch_out_d(ich)%temp`, the temperature held for channel output, rather than with a stored previous local estimate.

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

[`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L409-L429) estimates flow depth `dep_flow` (bounded to `[0.1, 2 * chd]`) from a triangular section using velocity floored at `0.01` m/s and `sd_chd(ich)` indexed by channel object `ich` rather than `sd_ch(ich)` (as resolved in [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L68-L83) from [`sd_hydsed_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_read.f90#L29-L55)), checking `wid_chan < 0.1` after dividing by `wid_chan`. Finally, [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L431-L452) evaluates the forward-Euler heat exchange, enforces the `0.001` °C lower bound, stores `tw_final`, and overwrites shared `wtemp` with equation 1:1.3.13:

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Mixed temperature $T_{\text{mix}}$ | `tw_init` | Calculated from `tw_up` (`ht1%temp`) and `tw_local` (°C) |
| Source flows and temperatures $Q_i, T_i$ | `trib1_flo`, `trib2_flo`, `q_ru_*`, `q_gw`, `trib*_temp`, `t_*` | Incoming `hin_d`, routing-unit depths, and trailing air means |
| Empirical temperature $T_{\text{reg}}$ | `5.0 + 0.75 * w%tave` | Equation 1:1.3.13 fallback and final `wtemp` assignment (°C) |
| Mean daily air temperature $T_{\text{air}}$ | `w%tave`, `wst(iwst)%weat%tave` | Weather station daily record (°C; `cli_lapse` offsets when [lapse](../../../introduction-1/basin-1/codes.bsn/lapse.md) `= 1` are not retained) |
| Bulk exchange coefficient $K$ | `k_e` | Calculated from `tw_init`, `tdx`, and `w%windsp` (W m⁻² °C⁻¹) |
| Equilibrium temperature $T_{\text{eq}}$ | `t_equil` | Calculated from `tdx`, `h_sr`, `h_atm`, and `k_e` (°C) |
| Actual water temperature $T$ | `tw_init` | Initial mixed temperature used in forward-Euler step (°C) |
| Net surface heat flux $H$ | `k_e * (t_equil - tw_init)` | Implicit numerator of `t_heat_exch` (W/m²) |
| Exchange factor $r$ | `k_e / k_factor * rttime` | Calculated dimensionless ratio (with $\Delta t =$ `rttime` d) |
| Travel time $\Delta t$ | `sd_ch_vel(ich)%rttime / 24` | Reach travel time in days (`sd_channel_sediment3` [Flow Rate and Velocity](flow-rate-and-velocity.md)) |
| Density and specific heat $\rho, c_p$ | `1000.`, `4186.` | Built-in constants (kg/m³, J kg⁻¹ °C⁻¹) |
| Representative flow depth $d$ | `dep_flow` | Triangular approximation from [wd](../../../introduction-1/channels/hyd-sed-lte.cha/wd.md), [dp](../../../introduction-1/channels/hyd-sed-lte.cha/dp.md), `vc`, and `ht2%flo` via `sd_chd(ich)` (m) |
| Analytical outlet temperature $T_{\text{exact}}$ | No code value | Theoretical exponential benchmark only |
| Outlet temperature $T_{\text{out}}$ | `tw_final` | `tw_init + t_heat_exch` bounded below by `0.001` °C |
| Temperature and shade inputs | `w_temp(0)`, `shf_db` | [temperature.cha](../../../introduction-1/channels/temperature.cha/README.md) and [shade_factor.shf](../../../introduction-1/channels/shade_factor.shf/README.md) are read, but `ch_temp` uses `w_temp(0)` defaults (`sf_on = 0`, `ssff = 0.5`) |

### Changes from SWAT 2009

SWAT 2009 estimated a well-mixed stream's daily temperature with the air-temperature regression in equation 1:1.3.13. SWAT+ retains the regression as an estimate and fallback and adds lagged pathway temperatures, tributary mixing and a travel-time-dependent surface heat calculation for routed main channels. [SWAT 2009 Theoretical Documentation, Section 1:1.3.4](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=67)

### Related literature

- Stefan and Preud'homme (1993) evaluated the relation between air and stream temperature and the lag in the stream's response. [SWAT 2009 Theoretical Documentation, Section 1:1.3.4](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=67)
- Ficklin et al. (2012) describe a stream-temperature model that distinguishes hydrologic source waters. [Development and Application of a Hydroclimatological Stream Temperature Model](https://doi.org/10.1029/2011WR011256)
- Edinger et al. (1974) describe equilibrium-temperature and bulk heat-exchange methods. Noa-Yarasca et al. (2023) apply an equilibrium approach with shade to SWAT. [An Improved Model of Shade-Affected Stream Temperature](https://hess.copernicus.org/articles/27/739/2023/)
- Du et al. (2018) added an equilibrium-temperature heat balance to the Ficklin model, using the same single travel-time step as equation 7:1.10.5. [Incorporation of the equilibrium temperature approach in a Soil and Water Assessment Tool hydroclimatological stream temperature model](https://doi.org/10.5194/hess-22-2343-2018)
- Peters et al. (2025) combine hydrologic mixing with surface heat exchange and evaluate the combined model. [The Integration of Hydrological and Heat Exchange Processes Improves Stream Temperature Simulations](https://onlinelibrary.wiley.com/doi/full/10.1002/hyp.70059)
