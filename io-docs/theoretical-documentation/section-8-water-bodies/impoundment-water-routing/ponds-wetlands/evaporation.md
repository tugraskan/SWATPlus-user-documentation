# Evaporation

Evaporation transfers standing water from a pond, wetland, or rice paddy to the atmosphere. Intercepted water on the leaves evaporates first. When standing water is present, the remaining demand at the ground surface is scaled by an open-water coefficient and reduced as the canopy grows. A bare water surface receives the full coefficient-scaled demand. At a leaf area index of 2, shading halves that demand, and at 4 or above the modeled demand at the ground surface is zero.

$$
E_{\text{max}} =
\begin{cases}
\eta_{\text{wet}} \left(1-\dfrac{L}{4}\right) E_{\text{rem}}, & L \le 4,\\
0, & L > 4.
\end{cases} \qquad \text{8:1.2.14}
$$

where $E_{\text{max}}$ is the maximum daily evaporation depth at the ground surface ($\text{mm}$), $\eta_{\text{wet}}$ is the dimensionless wetland evaporation coefficient, $L$ is the summed leaf area index across plants ($\text{m}^2/\text{m}^2$), and $E_{\text{rem}}$ is daily potential evapotranspiration remaining after evaporation of canopy interception ($\text{mm}$).

Snow can consume part or all of this demand through sublimation on days with mean air temperature above freezing. The remaining demand is met from standing water up to the volume already ponded when evaporation is calculated. Any demand still left after the ponded water is exhausted is available for soil evaporation.

$$
V_{\text{evap}} = \min\!\left(V_{\text{pond}},\;10 A_{\text{HRU}} E_{\text{surf}}\right) \qquad \text{8:1.2.15}
$$

where $V_{\text{evap}}$ is the volume evaporated over the day ($\text{m}^3$), $V_{\text{pond}}$ is the standing volume before this evaporation step ($\text{m}^3$), $A_{\text{HRU}}$ is the full area of the hydrologic response unit ($\text{ha}$), and $E_{\text{surf}}$ is the daily evaporation demand remaining after any snow sublimation ($\text{mm}$). The factor of 10 converts a millimetre over a hectare to cubic metres. This calculation expresses evaporation over the full response unit even when the wetted surface is smaller. It removes water from storage while leaving dissolved mass in the remaining water.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:1.2.14 Canopy-shaded demand | $E_{\text{max}} = \eta_{\text{wet}}(1 - L/4) E_{\text{rem}}$ ($L \le 4$) or $0$ | **Exact match in `et_act`** (uses `ihyd` database index to read HRU-indexed `wet_hyd`) |
| 8:1.2.15 Standing-water evaporation | $V_{\text{evap}} = \min(V_{\text{pond}}, 10 A_{\text{HRU}} E_{\text{surf}})$ | **Exact match in `et_act`** (over full HRU area; evaluated before rain and irrigation) |

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L305-L310) calls `et_act` before management and before the wetland balance in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L342) adds the day's rain and irrigation. [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L84-L110) subtracts canopy storage from `pet_day`, and remaining `pet` must exceed `1.0e-6` mm to reach the wetland calculation.

The coefficient lookup uses the wrong array index. [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L78-L85) populates `wet_hyd(iihru)` by HRU number and stores the hydrology database row in `wet_dat(isstor)%hyd`. With `wet(j)%flo > 0.`, `et_act` retrieves that database row as `ihyd` and indexes `wet_hyd(ihyd)` (see [Evaporation from Ponded Water](../../../section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/2-2.3.4-evaporation-from-ponded-water.md) for the `et_act` implementation).

If the database row differs from the HRU number, this reads another HRU's `evrsv` or the `0.7` struct default defined in [`reservoir_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90#L82-L94) (beyond [`hru_allo.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_allo.f90#L45-L53) bounds if the hydrology row number exceeds HRU count):

```fortran
      type wetland_hyd_data
        character(len=25) :: name = "default"
        real :: psa = 0.          !frac          |fraction of hru area at principal spillway (ie: when surface inlet riser flow starts)
        real :: pdep = 0.         !mm            |average depth of water at principal spillway
        real :: esa = 0.          !frac          |fraction of hru area at emergency spillway (ie: when starts to spill into ditch)
        real :: edep = 0.         !mm            |average depth of water at emergency spillway
        real :: k = .01           !mm/hr         |hydraulic conductivity of the wetland bottom
        real :: evrsv = .7        !none          |wetland evap coeff
        real :: acoef = 1.        !none          |vol-surface area coefficient for hru impoundment
        real :: bcoef = 1.        !none          |vol-depth coefficient for hru impoundment
        real :: ccoef = 1.        !none          |vol-depth coefficient for hru impoundment
        real :: frac = .5         !none          |fraction of hru that drains into impoundment
      end type wetland_hyd_data
```

[`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L165-L181) initializes `esleft` and deducts snow sublimation when `w%tave > 0.`, then converts `wet(j)%flo` to depth over `hru(j)%area_ha`, takes evaporation from ponded water first, and records `wet_wat_d(j)%evap` ($\text{m}^3$) and `hru(j)%water_evap` (mm) (see [Evaporation from Ponded Water](../../../section-2-hydrology/chapter-2-2-evapotranspiration/2-2.3-actual-evapotranspiration/2-2.3.4-evaporation-from-ponded-water.md)).

Soil-layer extraction is gated by `wet(j)%flo < 1.e-6` ([`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L202-L207)). While [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L137-L141) resets `hru(j)%water_evap` daily, `wet_wat_d(j)%evap` is reset only inside the positive-demand block and is read by [`wetland_output.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_output.f90#L19-L34).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Surface demand $E_{\text{max}}$ | `es_max` | Canopy-shaded ground/water demand in `et_act` (mm) |
| Evaporation coefficient $\eta_{\text{wet}}$ | `wet_hyd(ihyd)%evrsv` | [evap](../../../../introduction-1/wetlands/hydrology.wet/evap.md) (`0.6` if `<= 0` in `wet_read_hyd`; indexed by `ihyd`) |
| Summed leaf area index $L$ | `pcom(j)%lai_sum` | Plant community leaf area index across HRU plants ($\text{m}^2/\text{m}^2$) |
| Post-interception PET $E_{\text{rem}}$ | `pet` | `pet_day` minus canopy interception storage in `et_act` (mm) |
| Evaporated volume $V_{\text{evap}}$ | `wet_wat_d(j)%evap` | Volume removed from `wet(j)%flo` in `et_act` ($\text{m}^3$) |
| Pre-evaporation ponding $V_{\text{pond}}$ | `wet(j)%flo` | Active wetland volume converted via `wetvol_mm` ($\text{m}^3$) |
| HRU area $A_{\text{HRU}}$ | `hru(j)%area_ha` | [hru-data.hru](../../../../introduction-1/hydrologic-response-units/hru-data.hru/README.md) (ha) |
| Post-sublimation demand $E_{\text{surf}}$ | `esleft` | Remaining `es_max` after snow sublimation in `et_act` (mm) |
| Hydrology database pointer | `wet_dat(ires)%hyd` | [hyd](../../../../introduction-1/wetlands/wetland.wet/hyd.md) resolved to database row `ihyd` |

### Changes from SWAT 2009

SWAT 2009 equation 8:1.2.9 multiplies daily potential evapotranspiration by a coefficient of 0.6 and the water surface area. SWAT+ applies canopy shading to the demand remaining after interception, allows snow sublimation to consume part of that demand, and caps the full-HRU-area volume conversion against standing storage. [SWAT 2009 Theoretical Documentation, p. 523](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=552).

### Related literature

Sakaguchi et al. (2014b) developed a paddy water balance for SWAT and adapted its representation of evaporation using observations from an irrigated paddy. The SWAT+ source credits this study for the canopy-shading expression. [Development and evaluation of a paddy module for improving hydrological simulation in SWAT](https://doi.org/10.1016/j.agwat.2014.01.009).
