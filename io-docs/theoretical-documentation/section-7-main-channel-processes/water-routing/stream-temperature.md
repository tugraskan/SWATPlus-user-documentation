# Stream Temperature

Stream water temperature governs chemical reaction kinetics, dissolved oxygen solubility, and aquatic habitat suitability. SWAT+ simulates daily reach water temperature in two stages: (1) hydrologic mixing of upstream reach water with lagged local hillslope runoff, lateral flow, tile drainage, and groundwater components (Ficklin et al., 2012), and (2) atmospheric surface heat exchange toward an equilibrium water temperature (Edinger et al., 1974; Noa-Yarasca et al., 2023; Peters et al., 2025).

The initial mixed reach temperature $T_{w,\text{init}}$ combines upstream channel inflow with local subbasin water contributions using flow-weighted mixing:

$$T_{w,\text{init}} = \frac{Q_{\text{up}} \, T_{w,\text{up}} + Q_{\text{loc}} \, T_{w,\text{loc}}}{Q_{\text{up}} + Q_{\text{loc}}}$$

where $T_{w,\text{init}}$ is mixed initial reach water temperature ($^\circ\text{C}$), $Q_{\text{up}}$ and $T_{w,\text{up}}$ are upstream inflow volume ($\text{m}^3/\text{d}$) and temperature ($^\circ\text{C}$), and $Q_{\text{loc}}$ and $T_{w,\text{loc}}$ are local runoff/lateral/tile/groundwater volume ($\text{m}^3/\text{d}$) and lagged component temperature ($^\circ\text{C}$).

Over travel time $TT$ through the reach, solar radiation, atmospheric longwave exchange, evaporation, and conduction drive water temperature exponentially toward an equilibrium temperature $T_e$:

$$T_{w,\text{final}} = \max\left(0.001, \; T_{w,\text{init}} + \left(T_e - T_{w,\text{init}}\right)\left[1 - \exp\left(-\frac{K_e \, \Delta t_{\text{sec}}}{\rho_w \, c_p \, d}\right)\right]\right)$$

where:
- $T_{w,\text{final}}$ is daily outlet stream temperature ($^\circ\text{C}$)
- $T_e$ is equilibrium surface water temperature ($^\circ\text{C}$), incorporating riparian shading attenuation
- $K_e$ is bulk surface heat-exchange coefficient ($\text{W} \, \text{m}^{-2} \, ^\circ\text{C}^{-1}$)
- $\Delta t_{\text{sec}}$ is reach residence duration ($\text{s}$)
- $\rho_w$ is water density ($\text{kg/m}^3$)
- $c_p$ is specific heat capacity of water ($\text{J} \, \text{kg}^{-1} \, ^\circ\text{C}^{-1}$)
- $d$ is average water depth ($\text{m}$)

### Source Code Implementation

Stream temperature is computed at the end of [`sd_channel_control3.f90#L357`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L357) by calling [`ch_temp.f90#L1-L464`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L1-L464), while baseline air-temperature initialization (`ht1%temp = 5.0 + 0.75 * tave`) is set earlier at [`sd_channel_control3.f90#L107-L111`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L107-L111) (note `cli_lapse` does not apply `ob%plaps` or `ob%tlaps`).

**Critical `43ce5456` input & state caveats:**
- **`temperature.cha` and `shade_factor.shf` are ignored at runtime:** Although [`ch_read_temp.f90#L50-L56`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_temp.f90#L50-L56) parses `temperature.cha` into `w_temp(1:imax)`, [`ch_temp.f90#L189-L200`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L189-L200), [`ch_temp.f90#L361-L384`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L361-L384), and [`ch_temp.f90#L417-L425`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L417-L425) exclusively index `w_temp(0)` (the hardcoded defaults initialized in [`channel_data_module.f90#L169-L185`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/channel_data_module.f90#L169-L185)). Because `w_temp(0)%sf_on == 0`, `shf_db` (`shade_factor.shf`) is never evaluated and shading defaults to `ssff = 0.5`.
- **Database index & tributary loop defects:** `ch_temp.f90` uses `sd_chd(ich)` (database index) rather than `sd_ch(ich)`, loops over `ob(icmd)%obtyp_in` overwriting `ht1%temp` per tributary, computes surface heat exchange as a linear forward Euler step `tw_final = tw_init + t_heat_exch` at [`ch_temp.f90#L431-L441`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L431-L441) (rather than the analytical exponential relaxation shown above), and ends at [`ch_temp.f90#L452`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L452) by overwriting shared scalar `wtemp = 5.0 + 0.75 * tave` (these defects are logged in `MODEL_ISSUES.md`).

```fortran
      sno_lag = w_temp(0)%sno_lag            !snow lag time (1-3)
      gw_lag = w_temp(0)%gw_lag              !gw lag time (200-365)
      t_air = w%tave                         !air temperature
      lat_lag = w_temp(0)%lat_lag            !lat lag time (5-10)
      surf_lag = w_temp(0)%surf_lag          !surf_lag time (2-5)
      
      surf_lag_coef = w_temp(0)%surf_lag_coef    !surface air lag calibration coefficient (used also for snow)
      gw_lag_coef = w_temp(0)%gw_lag_coef        !gw air lag calibration coefficient
      lat_lag_coef = w_temp(0)%lat_lag_coef      !lateral air lag calibration coefficient
      sno_coef = w_temp(0)%sno_mlt               !contribution of snowmelt for contribution scenarios (currently not used)
      gw_coef = w_temp(0)%gw                     !contribution of gw flow for contribution scenarios (currently not used)
      sur_lat_coef = w_temp(0)%sur_lat           !contribution of surface and lateral flow for contribution scenarios (currently not used)
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`temperature.cha`](../../../introduction-1/channels/temperature.cha/README.md) | Parsed into `w_temp(1:imax)` by `ch_read_temp` but **ignored** (`ch_temp` reads `w_temp(0)` defaults) |
| [`shade_factor.shf`](../../../introduction-1/channels/shade_factor.shf/README.md) | Never read in `ch_temp` because `w_temp(0)%sf_on == 0` (`ssff` stays `0.5`) |
| [`lapse`](../../../introduction-1/basin-1/codes.bsn/lapse.md) | `cli_lapse` is called in `sd_channel_control3` without applying `ob%plaps`/`ob%tlaps` |
