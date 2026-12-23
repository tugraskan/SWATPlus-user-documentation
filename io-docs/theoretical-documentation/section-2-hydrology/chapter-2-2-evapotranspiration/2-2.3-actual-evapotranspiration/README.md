# 2:2.3 Actual Evapotranspiration

Once total potential evapotranspiration is determined, actual evaporation must be calculated. SWAT+ first evaporates any rainfall intercepted by the plant canopy ([Section 2:2.3.1](2-2.3.1-evaporation-of-intercepted-rainfall.md)). Next, SWAT+ calculates the maximum amount of transpiration ([Section 2:2.3.2](2-2.3.2-transpiration.md)) and the maximum amount of sublimation, ponded-water evaporation, and soil evaporation ([Section 2:2.3.3](2-2.3.3-sublimation-and-evaporation-from-the-soil/README.md) and [Section 2:2.3.4](2-2.3.4-evaporation-from-ponded-water.md)) using an approach based on Ritchie (1972).

Evaporative demand remaining after canopy evaporation is satisfied in sequence from snowpack sublimation (when daily mean air temperature is above freezing, 0 °C), standing water in wetlands and paddies (when ponded volume is positive), and soil water down to 500 mm. Unlike earlier conceptual descriptions where snow presence completely prevented soil evaporation, SWAT+ allows soil evaporation on snow-covered days whenever snowpack and ponded water are completely depleted before evaporative demand is exhausted, or when mean air temperature is at or below 0 °C (skipping sublimation). Actual plant transpiration is then computed during plant water uptake ([Section 5:2.2](../../../section-5-land-cover-plant/optimal-growth/water-uptake-by-plants/README.md)). This section covers:

* [2:2.3.1 Evaporation of Intercepted Rainfall](2-2.3.1-evaporation-of-intercepted-rainfall.md)
* [2:2.3.2 Transpiration](2-2.3.2-transpiration.md)
* [2:2.3.3 Sublimation and Evaporation from the Soil](2-2.3.3-sublimation-and-evaporation-from-the-soil/README.md)
* [2:2.3.4 Evaporation from Ponded Water](2-2.3.4-evaporation-from-ponded-water.md)

See **Source Code Implementation** below for the execution sequence, simplified HRU path, and current implementation notes.

### Source Code Implementation

| Process | Relationship to current SWAT+ code |
| --- | --- |
| Canopy evaporation ([2:2.3.1](2-2.3.1-evaporation-of-intercepted-rainfall.md)) | Always runs first in [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L97-L108); when `pet < 0.`, zeroes `ep_max` and `es_max`. |
| Maximum transpiration ([2:2.3.2](2-2.3.2-transpiration.md)) | Uses Penman–Monteith `ep_max` when `pet == 1` or computes `ep_max` from `lai_sum` when `pet /= 1` (`#L113-L120`), then applies the non-ponded demand cap (`#L151-L158`), before community uptake in [`pl_community.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L66-L73) and [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L93-L232). |
| Sublimation & soil evaporation ([2:2.3.3](2-2.3.3-sublimation-and-evaporation-from-the-soil/README.md)) | Computes `es_max` (`#L123-L137`), sublimates `hru(j)%sno_mm` when `w%tave > 0.` (`#L168-L181`), and extracts soil water down to `esd = 500.` mm when `wet(j)%flo < 1e-6` (`#L203-L259`). |
| Ponded-water evaporation ([2:2.3.4](2-2.3.4-evaporation-from-ponded-water.md)) | Overrides `es_max` (`#L139-L147`) and evaporates `wet(j)%flo` (`#L184-L200`) when standing water is present. |
| Simplified HRU ET | [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L176-L183) scales `pet` by `etco` and sets linear `aet = pet * sw / awc` without calling `et_act`. |

In [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L84-L270), SWAT+ executes actual ET partitioning in the following order:

1. Initialize local remaining demand `pet = pet_day` ([`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L84-L85)) and evaporate intercepted canopy water `canstor(j)` into `canev` ([`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L97-L108); note `canstor(j)` is only populated when `gampt = 1` in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L261-L264)).
2. When remaining PET exceeds `1.0e-6 mm` ([`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L110)): compute non-Penman–Monteith `ep_max` (`#L113-L120`), compute `es_max` for bare/vegetated soil (`#L123-L137`) or override `es_max` for ponded wetland/paddy HRUs (`#L139-L147`), and cap `es_max + ep_max` (`#L151-L158`).
3. Sublimate snowpack `hru(j)%sno_mm` when `w%tave > 0.` (`snoev`, [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L168-L181)).
4. Evaporate standing water `wet(j)%flo` into `wet_wat_d(j)%evap` / `hru(j)%water_evap` ([`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L184-L200)).
5. Evaporate from soil layers down to `esd = 500 mm` when `wet(j)%flo < 1e-6` ([`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L203-L259)), record combined surface/soil evaporation `es_day = max(0., es_max - esleft)` (`#L262`), and recompute total HRU soil water `soil(j)%sw` (`#L265-L269`).
6. Partition `ep_max` among community plants in [`pl_community.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L66-L73) and extract actual transpiration `ep_day` in [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L93-L232).

From [`et_act.f90#L84-L85`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L84-L85) (daily remaining-demand initialization):

```fortran
      j = ihru
      pet = pet_day
```

From [`et_act.f90#L110`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L110) (post-canopy demand threshold):

```fortran
      if (pet > 1.0e-6) then
```

From [`et_act.f90#L265-L269`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L265-L269) (post-evaporation profile soil water update):

```fortran
      !! update total soil water content
      soil(j)%sw = 0.
      do ly = 1, soil(j)%nly
        soil(j)%sw = soil(j)%sw + soil(j)%phys(ly)%st
      end do
```

Finally, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L503) (see [Chapter 2:2](../README.md)) sums daily HRU actual evapotranspiration as `etday = ep_day + es_day + canev`, where `es_day` already includes sublimation (`snoev`), ponded-water evaporation (`hru(j)%water_evap`), and soil-layer evaporation ([`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L744-L748)). Simplified [`hru-lte`](../../../../introduction/basin/spatial-objects.md#hydrologic-response-unit-hru-and-hru-lte) objects instead compute actual ET linearly as `pet * sw / awc` scaled by `etco` in [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L176-L183).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| HRU potential ET | `pet_day` | Calculated in [Section 2:2.2](../2-2.2-potential-evapotranspiration/README.md) (`mm H2O`) |
| Post-canopy remaining demand | `pet` | Initialized from `pet_day` and reduced by `canstor(j)` (`mm H2O`) |
| Canopy interception evaporation | `canev` | Computed in [Section 2:2.3.1](2-2.3.1-evaporation-of-intercepted-rainfall.md) (`mm H2O`) |
| Maximum / actual transpiration | `ep_max`, `ep_day` | Computed in [Section 2:2.3.2](2-2.3.2-transpiration.md) (`mm H2O`) |
| Maximum / actual soil & surface evaporation | `es_max`, `es_day` | Combined sublimation, ponded-water, and soil-layer evaporation (`mm H2O`) |
| Updated profile soil water | `soil(j)%sw` | Sum of `soil(j)%phys(ly)%st` over all `soil(j)%nly` layers (`mm H2O`) |
| Daily HRU actual ET | `etday` | Summed as `ep_day + es_day + canev` in [`hru_control.f90#L503`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L503) (`mm H2O`) |

### Changes from SWAT 2009

SWAT+ moves actual ET partitioning into [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L84-L270), inserts wetland and paddy standing-water evaporation between snow sublimation (`w%tave > 0.`) and soil-layer evaporation (`wet(j)%flo < 1e-6`), gates downstream actual ET steps on `pet > 1.0e-6`, and adds plant-community transpiration partitioning in [`pl_community.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L66-L73) and [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L93-L232), and adds a linear-SW path for `hru-lte` units.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:2.3. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Ritchie, J. T. (1972). A model for predicting evaporation from a row crop with incomplete cover. *Water Resources Research*, 8(5), 1204–1213. [DOI](https://doi.org/10.1029/WR008i005p01204)
