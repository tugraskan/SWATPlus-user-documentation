# Stream Temperature

Stream temperature affects reaction rates, dissolved oxygen solubility, and aquatic habitat. Water arrives at a reach with a thermal history. Surface runoff responds to recent weather, while water that has travelled through soil or groundwater typically reflects a longer period. Once in the channel, water gains or loses heat at its surface as it travels downstream.

#### Temperature of incoming water

When source waters mix, each contributes heat in proportion to its water volume and temperature. For water of uniform density and specific heat, the heat balance gives a flow-weighted temperature.

$$
T_{\text{mix}}=\frac{\sum_i Q_i T_i}{\sum_i Q_i}
$$

where $T_{\text{mix}}$ is the mixed temperature (°C), and $Q_i$ and $T_i$ are the flow rate (cubic metres per second) and temperature (°C) of source $i$. The index runs over the contributing sources. Daily volumes give the same average when all sources use the same time interval.

The component approach estimates source temperatures from trailing means of daily maximum and minimum air temperature. It uses separate averaging windows for snowmelt, surface runoff, lateral soil flow and groundwater. Short windows preserve the effect of recent weather. Longer windows damp brief warm and cold spells. The resulting local estimate is then combined with the upstream estimate using the same mixing principle.

An empirical estimate is available when suitable water-source temperatures are unavailable.

$$
T_{\text{reg}} = 5.0 + 0.75\, T_{\text{air}} \qquad \text{1:1.3.13}
$$

where $T_{\text{reg}}$ is the empirical water temperature (°C) and $T_{\text{air}}$ is mean daily air temperature (°C). The intercept is 5.0 °C and the slope is dimensionless.

#### Surface heat exchange during travel

Equilibrium temperature is the temperature at which net surface heat exchange would be zero under the day's weather. Absorbed shortwave radiation warms the reach, while shade reduces that input. Atmospheric longwave radiation and exchange with the air also affect the balance. The bulk heat-exchange coefficient summarizes how quickly net heat flux changes with the difference between actual and equilibrium temperature.

$$
H=K\left(T_{\text{eq}}-T\right)
$$

where $H$ is the net surface heat flux (watts per square metre, positive into the water), $K$ is the bulk heat-exchange coefficient (watts per square metre per degree Celsius), and $T_{\text{eq}}$ and $T$ are equilibrium and actual water temperature (°C).

A shallow stream has less water to heat per unit surface area, and a slower passage gives the atmosphere more time to act. The dimensionless exchange factor compares travel time with the thermal response time of the water column.

$$
r=\frac{K\,\Delta t}{\rho c_p d}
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
T_{\text{exact}}=T_{\text{mix}}+(T_{\text{eq}}-T_{\text{mix}})\bigl(1-\exp(-r)\bigr)
$$

where $T_{\text{exact}}$ is the analytical outlet temperature (°C), $T_{\text{mix}}$ is the initial mixed temperature (°C), $T_{\text{eq}}$ is the equilibrium temperature (°C), and $r$ is the dimensionless exchange factor.

SWAT+ evaluates heat flux once at the initial temperature and applies that flux over the full travel time. This forward Euler step approximates the exponential response when the exchange factor is small. When the factor exceeds one, the computed temperature can cross equilibrium. A lower bound keeps the final estimate at or above 0.001 °C.

$$
T_{\text{out}} = \max\!\left(0.001,\ T_{\text{mix}}+r(T_{\text{eq}}-T_{\text{mix}})\right)
$$

where $T_{\text{out}}$ is the calculated outlet temperature (°C), $T_{\text{mix}}$ is the initial mixed temperature (°C), $T_{\text{eq}}$ is the equilibrium temperature (°C), and $r$ is the dimensionless exchange factor.

### Source Code Implementation

#### Weather and mixing

[`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L106-L115) sets the initial `ht1%temp` and shared `wtemp` from station mean air temperature. When `lapse == 1`, [`cli_lapse.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_lapse.f90#L17-L35) computes `ob%plaps` and `ob%tlaps`. The controller writes back the original weather record without adding those offsets, and [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L126-L146) reloads the station weather.

[`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L152-L181) replaces `ht1` with the channel object's already assigned outflow hydrograph. For each `"chandeg"` entry it computes a fresh temperature using that entry and, if present, the immediately preceding entry of any type. A combined flow below `1.e-6` cubic metres per second uses the air-temperature regression. Any nonchannel entry also writes the regression, so input order matters. A routing unit following a tributary can overwrite the tributary estimate, and with three or more tributaries the loop retains only the final pair's estimate if a tributary comes last.

[`channel_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/channel_data_module.f90#L169-L186) supplies default averaging windows of 2 days for snowmelt, 5 for runoff, 10 for lateral flow, and 250 for groundwater. [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L187-L200) reads these defaults from `w_temp(0)`, along with temperature multipliers of `0.75` and component multipliers of `1`. [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L203-L253) collects routing-unit depths and takes a groundwater term from `hdsep1%flo_gwsw`, converted to cubic metres per second and capped from above at `10`. Without a temperature gauge the local estimate takes `tw_def`. With a gauge, [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L254-L324) uses trailing air temperatures with a component floor of `0.01` °C and a snowmelt ceiling of `2.5` °C.

[`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L328-L355) divides the local thermal contributions by `q_ru_wyld` and omits the explicit groundwater numerator term when `gwflow == 1`. If the resulting local estimate differs from the current `ch_out_d(ich)%temp` by more than `5` °C, it substitutes the air-temperature regression. The routing-unit loop uses inconsistent element indices and weights only snowmelt by its element fraction. The local and initial mixing calculations combine routing-unit depths with flow rates without a common units conversion. In the initial calculation, the first flow weight is `ht1%flo / 86400`, drawn from the outflow hydrograph assigned to `ht1`, even though its temperature was assigned in the tributary loop. These mixed units prevent a consistent flow-weighted heat balance.

#### Heat exchange and reporting

[`ch_read_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_temp.f90#L39-L56) reads `temperature.cha` records into `w_temp(1:imax)`. [`shade_factor_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/shade_factor_read.f90#L24-L51) reads `shade_factor.shf` records into `shf_db`. The temperature calculation takes its heat-exchange settings from `w_temp(0)`, whose `sf_on` defaults to `0`. The shade table is consequently bypassed, and the reduction fraction `ssff` stays at `0.5`. [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L361-L405) limits calibrated dew point to air temperature, computes `k_e` using initial water temperature, the mean of initial temperature and dew point, and wind speed, then estimates `t_equil` from dew point and absorbed shortwave and atmospheric longwave radiation.

[`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L409-L429) estimates flow depth from triangular geometry, routed outflow and velocity. It floors velocity at 0.01 metres per second and uses the default geometry divisor of 1.5. It applies a 0.1-metre minimum to the computed flow depth, followed by a cap of twice the database channel depth. It uses `sd_chd(ich)`, indexing a database array with the channel object number. Normal initialization resolves the database record before copying geometry into `sd_ch(ich)`, as shown in [`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L68-L83). The temperature calculation can read another reach's geometry or go out of bounds when the object number exceeds the database array's upper bound, which is set in [`sd_hydsed_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_read.f90#L29-L55). It also uses width as a divisor before testing for narrow channels.

[`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_temp.f90#L431-L452) converts travel time from hours to days and divides the water column's heat capacity per unit area by `86400` to use the daily time basis. This produces the same exchange factor as the equation with travel time in seconds. The routine applies the linear increment, floors `tw_final`, then assigns it to `ht2%temp`, channel storage, and the daily outflow scratch record.

The controller copies `ht2` into `ob(icmd)%hd(1)` before calling the temperature routine, as shown in [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L330-L357). It later replaces `ch_out_d` from that previously copied hydrograph in [`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L370-L372). The newly calculated temperature therefore stays in channel storage and the working `ht2`. Downstream objects and the overwritten daily outflow record receive the earlier temperature. The final `wtemp` assignment separately writes the air regression to a shared scalar, which [`sd_channel_output.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_output.f90#L30-L40) prints in daily channel rows. This field can carry the last processed reach's regression estimate across multiple rows because [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L574-L583) writes the reaches in a later loop.

| Input | How SWAT+ uses it |
| --- | --- |
| [`temperature.cha`](../../../introduction-1/channels/temperature.cha/README.md) | Reads named records. `ch_temp` uses record `0`, so the file's parameter values do not control the calculation. |
| [`shade_factor.shf`](../../../introduction-1/channels/shade_factor.shf/README.md) | Reads the shade table. The default record leaves the shade lookup disabled and uses a reduction fraction of `0.5`. |
| [`lapse`](../../../introduction-1/basin-1/codes.bsn/lapse.md) | Setting `1` calls `cli_lapse`, but the channel controller does not apply the computed offsets. |

### Changes from SWAT 2009

SWAT 2009 estimated a well-mixed stream's daily temperature with the air-temperature regression in equation 1:1.3.13. SWAT+ retains the regression as an estimate and fallback and adds lagged pathway temperatures, tributary mixing and a travel-time-dependent surface heat calculation for routed main channels. [SWAT 2009 Theoretical Documentation, Section 1:1.3.4](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=67)

### Related literature

- Stefan and Preud'homme (1993) evaluated the relation between air and stream temperature and the lag in the stream's response. [SWAT 2009 Theoretical Documentation, Section 1:1.3.4](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=67)
- Ficklin et al. (2012) describe a stream-temperature model that distinguishes hydrologic source waters. [Development and Application of a Hydroclimatological Stream Temperature Model](https://doi.org/10.1029/2011WR011256)
- Edinger et al. (1974) describe equilibrium-temperature and bulk heat-exchange methods. Noa-Yarasca et al. (2023) apply an equilibrium approach with shade to SWAT. [An Improved Model of Shade-Affected Stream Temperature](https://hess.copernicus.org/articles/27/739/2023/)
- Peters et al. (2025) combine hydrologic mixing with surface heat exchange and evaluate the combined model. [The Integration of Hydrological and Heat Exchange Processes Improves Stream Temperature Simulations](https://onlinelibrary.wiley.com/doi/full/10.1002/hyp.70059)
