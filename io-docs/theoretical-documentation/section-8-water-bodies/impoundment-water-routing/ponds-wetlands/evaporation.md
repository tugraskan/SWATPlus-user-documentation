# Evaporation

Evaporation transfers standing water from a pond, wetland, or rice paddy to the atmosphere. Intercepted water on the leaves evaporates first. When standing water is present, the remaining demand at the ground surface is scaled by an open-water coefficient and reduced as the canopy grows. A bare water surface receives the full coefficient-scaled demand. At a leaf area index of 2, shading halves that demand, and at 4 or above the modeled demand at the ground surface is zero.

$$
E_{\text{max}} =
\begin{cases}
\eta_{\text{wet}} \left(1-\dfrac{L}{4}\right) E_{\text{rem}}, & L \le 4,\\
0, & L > 4.
\end{cases}
$$

where $E_{\text{max}}$ is the maximum daily evaporation depth at the ground surface ($\text{mm}$), $\eta_{\text{wet}}$ is the dimensionless wetland evaporation coefficient, $L$ is the summed leaf area index across plants ($\text{m}^2/\text{m}^2$), and $E_{\text{rem}}$ is daily potential evapotranspiration remaining after evaporation of canopy interception ($\text{mm}$).

Snow can consume part or all of this demand through sublimation on days with mean air temperature above freezing. The remaining demand is met from standing water up to the volume already ponded when evaporation is calculated. Any demand still left after the ponded water is exhausted is available for soil evaporation.

$$
V_{\text{evap}} = \min\!\left(V_{\text{pond}},\;10 A_{\text{HRU}} E_{\text{surf}}\right)
$$

where $V_{\text{evap}}$ is the volume evaporated over the day ($\text{m}^3$), $V_{\text{pond}}$ is the standing volume before this evaporation step ($\text{m}^3$), $A_{\text{HRU}}$ is the full area of the hydrologic response unit ($\text{ha}$), and $E_{\text{surf}}$ is the daily evaporation demand remaining after any snow sublimation ($\text{mm}$). The factor of 10 converts a millimetre over a hectare to cubic metres. This calculation expresses evaporation over the full response unit even when the wetted surface is smaller. It removes water from storage while leaving dissolved mass in the remaining water.

### Source Code Implementation

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L305-L310) calls `et_act` before management and before the wetland routine in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L342) adds the day's rain and irrigation. [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L84-L110) subtracts canopy storage from `pet_day`. The remaining `pet` must exceed `1.0e-6` mm to reach the wetland calculation. With `wet(j)%flo > 0.`, [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L139-L159) replaces `es_max` with the ponded-water expression using `pcom(j)%lai_sum` and skips the plant-plus-soil demand adjustment in the unponded branch.

The coefficient lookup uses the wrong index. [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L78-L85) populates `wet_hyd(iihru)` by HRU number and stores the hydrology database row in `wet_dat(isstor)%hyd`. [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L139-L146) retrieves that database row as `ihyd` and uses it to index `wet_hyd`. If the indices differ, the routine can use another HRU's coefficient or an unassigned slot's `0.7` default from [`reservoir_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90#L82-L96). The lookup can exceed the bounds allocated in [`hru_allo.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_allo.f90#L45-L53) if the database row exceeds the HRU count.

[`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L165-L181) initializes `esleft` and reduces it for sublimation when `w%tave > 0.`. [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L183-L207) converts `wet(j)%flo` to depth using `hru(j)%area_ha`, deducts the available evaporation, and records `wet_wat_d(j)%evap` in cubic metres and `hru(j)%water_evap` in millimetres. Soil-layer extraction is gated by `wet(j)%flo < 1.e-6` m³. The HRU depth is reset daily in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L137-L141). The wetland volume is reset inside the positive-demand block, so it can retain an earlier value on days when that block is skipped. [`wetland_output.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_output.f90#L19-L34) uses that daily value in printed and aggregated output.

| Input | How SWAT+ uses it |
| --- | --- |
| [`evap`](../../../../introduction-1/wetlands/hydrology.wet/evap.md) | Intended to provide the coefficient `evrsv`. [`wet_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read_hyd.f90#L53-L63) substitutes `0.6` for nonpositive entries. The daily lookup can select a different HRU's coefficient. |
| [`hyd`](../../../../introduction-1/wetlands/wetland.wet/hyd.md) | Names the hydrology record. The resolved database row is used as an HRU array index in the daily coefficient lookup. |

### Changes from SWAT 2009

SWAT 2009 equation 8:1.2.9 multiplies daily potential evapotranspiration by a coefficient of 0.6 and the water surface area. SWAT+ applies canopy shading to the demand remaining after interception, allows snow sublimation to consume part of that demand, and caps the full-HRU-area volume conversion against standing storage. [SWAT 2009 Theoretical Documentation, p. 523](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=552).

### Related literature

Sakaguchi et al. (2014b) developed a paddy water balance for SWAT and adapted its representation of evaporation using observations from an irrigated paddy. The SWAT+ source credits this study for the canopy-shading expression. [Development and evaluation of a paddy module for improving hydrological simulation in SWAT](https://doi.org/10.1016/j.agwat.2014.01.009).
