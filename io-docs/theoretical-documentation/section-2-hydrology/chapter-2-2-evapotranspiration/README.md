# Chapter 2:2 Evapotranspiration

Evapotranspiration is a collective term that includes all processes by which water at the earth's surface is converted to water vapor. It includes evaporation of rainfall intercepted by the plant canopy, plant transpiration, snow sublimation, evaporation from the soil, and evaporation from ponded water in wetlands and paddies ([Section 2:2.3.4](2-2.3-actual-evapotranspiration/2-2.3.4-evaporation-from-ponded-water.md)).

Evapotranspiration is the primary mechanism by which water is removed from a watershed. Roughly 62% of the precipitation that falls on the continents is evapotranspired. Evapotranspiration exceeds runoff in most river basins and on all continents except Antarctica (Dingman, 1994).

The difference between precipitation and evapotranspiration is the water available for human use and management. An accurate estimation of evapotranspiration is critical in the assessment of water resources and the impact of climate and land use change on those resources. This chapter covers:

* [2:2.1 Canopy Storage](2-2.1-canopy-storage.md)
* [2:2.2 Potential Evapotranspiration](2-2.2-potential-evapotranspiration/README.md)
* [2:2.3 Actual Evapotranspiration](2-2.3-actual-evapotranspiration/README.md)

See **Source Code Implementation** below for subroutine call order, code switches, input mappings, and numerical thresholds.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Canopy storage ([2:2.1](2-2.1-canopy-storage.md)) | 2:2.1.1–2:2.1.3 | Dispatched from [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L261-L264) via [`sq_canopyint.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_canopyint.f90#L1-L93) only when `bsn_cc%gampt == 1`. |
| Potential ET ([2:2.2](2-2.2-potential-evapotranspiration/README.md)) | 2:2.2.S1, 2:2.2.1–2:2.2.24 | Called via `call et_pot` ([`hru_control.f90#L306`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L306)) into [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L1-L283), dispatching on `bsn_cc%pet` (`0`–`3`) and scaling by `pet_co`. |
| Actual ET partitioning ([2:2.3](2-2.3-actual-evapotranspiration/README.md)) | — | Called immediately after via `call et_act` ([`hru_control.f90#L307`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L307)) into [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L1-L272); plant transpiration `ep_day` is computed later in [`pl_community.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L66-L73) and [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L93-L232). |
| Daily HRU actual ET | 2:2.S1 | Direct ([`hru_control.f90#L502-L503`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L502-L503)): `etday = ep_day + es_day + canev`. |
| Simplified HRU-LTE ET | — | [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L162-L183) computes Hargreaves or Priestley–Taylor `pet` and linear `aet = pet * sw / awc` without calling `et_pot` or `et_act`. |

For standard HRUs ([Spatial Objects](../../../introduction/basin/spatial-objects.md)), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L305-L307) calls [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L1-L283) to compute daily potential evapotranspiration (`pet_day`, and `ep_max` under Penman–Monteith) and then calls [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L1-L272) to evaporate canopy storage (`canev`), partition remaining demand, sublimate snow (`snoev`), evaporate ponded wetland/paddy water (`hru(j)%water_evap`), and evaporate soil water (`es_day`). Earlier in the daily HRU sequence, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L261-L264) calls [`sq_canopyint.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_canopyint.f90#L1-L93) only when `bsn_cc%gampt == 1` (Green & Ampt infiltration; see [Section 2:2.1](2-2.1-canopy-storage.md) for this suspected gating defect).

Actual transpiration (`ep_day`) is computed later in the HRU loop during plant community growth ([`pl_community.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L66-L73) and [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L93-L232)), after which [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L503) sums total daily HRU actual evapotranspiration:

$$E_a = E_{t,\text{act}} + E_{s,\text{tot}} + E_{\text{can}} \qquad \text{2:2.S1}$$

where:

* $E_a$ (`etday`) is total daily actual evapotranspiration (`mm H2O`),
* $E_{t,\text{act}}$ (`ep_day`) is actual transpiration (`mm H2O`),
* $E_{s,\text{tot}}$ (`es_day`) is total evaporation from snow sublimation, ponded water, and soil (`mm H2O`), and
* $E_{\text{can}}$ (`canev`) is evaporation of intercepted canopy water (`mm H2O`).

ET dispatch in [`hru_control.f90#L305-L307`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L305-L307):

```fortran
        !! compute evapotranspiration
        call et_pot
        call et_act
```

Daily HRU actual ET sum in [`hru_control.f90#L502-L503`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L502-L503):

```fortran
        !! compute actual ET for day in HRU
        etday = ep_day + es_day + canev
```

**LTE HRU path.** Simplified HRU-LTE objects ([Spatial Objects](../../../introduction/basin/spatial-objects.md) and [`hru-lte.hru`](../../../introduction-1/hydrologic-response-units/hru-lte.hru/README.md)) do not call `et_pot` or `et_act`. Instead, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L162-L183) computes `pet` directly using either the Hargreaves or simplified Priestley–Taylor formula, scales by `hlt(isd)%etco`, and sets daily actual ET linearly as `aet = pet * hlt(isd)%sw / hlt(isd)%awc` without canopy interception, sublimation, or soil-layer partitioning.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $E_a$ | `etday` | Daily HRU actual evapotranspiration summed at [`hru_control.f90#L503`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L503) (`mm H2O`) |
| $E_{t,\text{act}}$ | `ep_day` | Accumulated actual plant transpiration (`mm H2O`, [`pl_waterup.f90#L231`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L231)) |
| $E_{s,\text{tot}}$ | `es_day` | Combined sublimation, ponded-water, and soil-layer evaporation (`mm H2O`, [`et_act.f90#L262`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L262)) |
| $E_{\text{can}}$ | `canev` | Evaporated canopy storage (`mm H2O`, [`et_act.f90#L97-L108`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L97-L108)) |

### Changes from SWAT 2009

SWAT+ reorganizes the SWAT 2009 HRU ET routines into [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L1-L283) and [`et_act.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L1-L272), adds ponded wetland and paddy evaporation (`hru(j)%water_evap`) inside `et_act`, gates `sq_canopyint` on `gampt == 1` (`codes.bsn`), dispatches on [`pet`](../../../introduction-1/basin-1/codes.bsn/pet.md) in `codes.bsn`, and provides a separate linear-SW ET path for simplified `hru-lte` spatial objects.

### Related literature

* Dingman, S. L. (1994). *Physical Hydrology*. Prentice-Hall, Inc., Englewood Cliffs, NJ.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §2:2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
