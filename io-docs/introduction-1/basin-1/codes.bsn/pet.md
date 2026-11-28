---
description: Potential evapotranspiration (PET) method
---

# pet

**Code reference:** `bsn_cc%pet` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_module.f90#L20), [read](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_read_cc.f90#L24)).

Selects the method used to obtain daily potential evapotranspiration in [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/et_pot.f90#L115-L278) (struct default `0`). When `pet = 3`, [`basin_read_cc.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_read_cc.f90#L30-L40) opens `pet.cli` and SWAT+ uses imported daily PET values linked through [pet](../../climate/weather-sta.cli/pet.md) in [**weather-sta.cli**](../../climate/weather-sta.cli/) and [**pet.cli**](../../climate/pet.cli/).

| Code | Option |
| ---- | ------ |
| 0 | Priestley-Taylor method |
| 1 | Penman-Monteith method |
| 2 | Hargreaves method |
| 3 | Read daily PET values from **pet.cli** |

The method also sets potential plant transpiration. On SWAT+ dev, with `pet = 1` the Penman-Monteith canopy value from [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/et_pot.f90#L254-L256) is kept; for the other methods [`et_act.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/et_act.f90#L113-L120) sets it from the community leaf area index:

$$E_{p,\max} = \min\!\left(\frac{\text{LAI}}{3}\,E_0,\; E_0\right)$$

where $E_{p,\max}$ is potential plant transpiration (mm), $\text{LAI}$ is the community leaf area index, and $E_0$ is PET after canopy evaporation (mm). SWAT+ main applied this LAI equation for every method, replacing the Penman-Monteith value.
