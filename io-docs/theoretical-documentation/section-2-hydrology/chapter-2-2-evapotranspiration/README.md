# Chapter 2:2 Evapotranspiration

Evapotranspiration is a collective term that includes all processes by which water at the earth's surface is converted to water vapor. It includes evaporation of rainfall intercepted by the plant canopy, plant transpiration, snow sublimation, evaporation from the soil, and evaporation from ponded water in wetlands and paddies (Section 2:2.3.4).

Evapotranspiration is the primary mechanism by which water is removed from a watershed. Roughly 62% of the precipitation that falls on the continents is evapotranspired. Evapotranspiration exceeds runoff in most river basins and on all continents except Antarctica (Dingman, 1994).

The difference between precipitation and evapotranspiration is the water available for human use and management. An accurate estimation of evapotranspiration is critical in the assessment of water resources and the impact of climate and land use change on those resources.

### Source Code Implementation

For standard HRUs ([Spatial Objects](../../../introduction/basin/spatial-objects.md)), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L305-L307) calls [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L1-L283) to compute daily potential evapotranspiration (`pet_day`, and `ep_max` under Penman–Monteith) and then calls [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L1-L272) to evaporate canopy storage (`canev`), partition remaining demand, sublimate snow (`snoev`), evaporate ponded wetland/paddy water (`hru(j)%water_evap`), and evaporate soil water (`es_day`). Earlier in the daily HRU sequence, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L261-L264) calls [`sq_canopyint.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_canopyint.f90#L1-L93) only when `bsn_cc%gampt == 1` (Green & Ampt infiltration; see Section 2:2.1 for this suspected gating defect).

Actual transpiration (`ep_day`) is computed later in the HRU loop during plant community growth (`pl_community` / `pl_waterup`), after which [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L503) sums total daily HRU actual evapotranspiration:

$$E_a = E_{t,\text{act}} + E_{s,\text{tot}} + E_{\text{can}}$$                                                                                                                  2:2.S1

where $E_a$ (`etday`) is total daily actual evapotranspiration (`mm H2O`), $E_{t,\text{act}}$ (`ep_day`) is actual transpiration (`mm H2O`), $E_{s,\text{tot}}$ (`es_day`) is total evaporation from snow sublimation, ponded water, and soil (`mm H2O`), and $E_{\text{can}}$ (`canev`) is evaporation of intercepted canopy water (`mm H2O`).

From [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L503):

```fortran
        !! compute actual ET for day in HRU
        etday = ep_day + es_day + canev
```

**LTE HRU path.** Simplified HRU-LTE objects ([Spatial Objects](../../../introduction/basin/spatial-objects.md)) do not call `et_pot` or `et_act`. Instead, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L162-L184) computes `pet` directly using either the Hargreaves or simplified Priestley–Taylor formula, scales by `hlt(isd)%etco`, and sets daily actual ET linearly as `aet = pet * hlt(isd)%sw / hlt(isd)%awc` without canopy interception, sublimation, or soil-layer partitioning.

### Related literature

* Dingman (1994) — *Inherited from SWAT 2009* (global water-balance context cited in the [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf); not independently opened).
