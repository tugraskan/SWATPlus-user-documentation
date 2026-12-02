# 2:2.3 Actual Evapotranspiration

Once total potential evapotranspiration is determined, actual evaporation must be calculated. SWAT+ first evaporates any rainfall intercepted by the plant canopy (Section 2:2.3.1). Next, SWAT+ calculates the maximum amount of transpiration (Section 2:2.3.2) and the maximum amount of sublimation, ponded-water evaporation, and soil evaporation (Sections 2:2.3.3–2:2.3.4) using an approach based on Ritchie (1972).

Evaporative demand remaining after canopy evaporation is satisfied in sequence from snowpack sublimation (when daily mean air temperature is above freezing, `0 °C`), standing water in wetlands and paddies (when ponded volume is positive), and soil water down to `500 mm`. Unlike earlier conceptual descriptions where snow presence completely prevented soil evaporation, SWAT+ allows soil evaporation on snow-covered days whenever snowpack and ponded water are completely depleted before evaporative demand is exhausted, or when mean air temperature is at or below `0 °C` (skipping sublimation). Actual plant transpiration is then computed during plant water uptake (Section 5:2.2). See **Source Code Implementation** below for the execution sequence, simplified HRU path, and current implementation notes.

### Source Code Implementation

In [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L84-L270), SWAT+ executes actual ET partitioning in the following order:

1. Evaporate intercepted canopy water `canstor(j)` into `canev` ([`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L97-L108); note `canstor(j)` is only populated when `gampt = 1` in `hru_control.f90#L262-L264`).
2. When remaining PET exceeds `1.0e-6 mm` ([`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L110)): compute non-Penman–Monteith `ep_max` (`#L113-L120`), compute `es_max` for bare/vegetated soil (`#L123-L137`) or override `es_max` for ponded wetland/paddy HRUs (`#L139-L147`), and cap `es_max + ep_max` (`#L151-L158`).
3. Sublimate snowpack `hru(j)%sno_mm` when `w%tave > 0.` (`snoev`, [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L168-L181)).
4. Evaporate standing water `wet(j)%flo` into `wet_wat_d(j)%evap` / `hru(j)%water_evap` ([`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L184-L200)).
5. Evaporate from soil layers down to `esd = 500 mm` when `wet(j)%flo < 1e-6` ([`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L203-L259)), and record combined surface/soil evaporation `es_day = max(0., es_max - esleft)` (`#L262`).
6. Partition `ep_max` among community plants in [`pl_community.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L66-L73) and extract actual transpiration `ep_day` in [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L93-L232).

Finally, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L503) sums daily HRU actual evapotranspiration as `etday = ep_day + es_day + canev`, where `es_day` already includes sublimation (`snoev`), ponded-water evaporation (`hru(j)%water_evap`), and soil-layer evaporation ([`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L744-L748)). Simplified [`hru-lte`](../../../../introduction/basin/spatial-objects.md#hydrologic-response-unit-hru-and-hru-lte) objects instead compute actual ET linearly as `pet * sw / awc` scaled by `etco` in [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L180-L184).

### Related literature

* Ritchie (1972) — *Inherited from SWAT 2009* (cited in the [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf); not independently opened).
* Sequential snow/wetland/soil partitioning and `pet > 1.0e-6` guard in `et_act.f90` — *Code-only safeguard*.
