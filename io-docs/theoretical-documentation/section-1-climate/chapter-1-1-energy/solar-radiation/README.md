---
icon: sun-bright
---

# 1:1.2 Solar Radiation

This section follows solar energy from the top of the atmosphere to the ground, then describes daily radiation, the absence of an hourly radiation calculation, and the radiation terms used in potential evapotranspiration:

* [1:1.2.1 Extraterrestrial Radiation](1-1.2.1-extraterrestrial-radiation.md)
* [1:1.2.2 Solar Radiation under Cloudless Skies](1-1.2.2-solar-radiation-under-cloudless-skies.md)
* [1:1.2.3 Daily Solar Radiation](1-1.2.3-daily-solar-radiation.md)
* [1:1.2.4 Hourly Solar Radiation](1-1.2.4-hourly-solar-radiation.md)
* [1:1.2.5 Daily Net Radiation](1-1.2.5-daily-net-radiation.md)

See **Source Code Implementation** on each page for how SWAT+ computes clear-sky bounds, reads or generates daily radiation, and evaluates net radiation in potential evapotranspiration routines.

### Source Code Implementation

The **Source Code Implementation** sections distinguish quantities calculated by the current SWAT+ code from intermediate theory expressions. In particular, the code calculates a clear-sky maximum in [`cli_clgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L68-L120), while the daily radiation used by the model may be read from a station file or generated from a weather generator's monthly mean. The net-radiation page describes the standard HRU PET calculation in [`et_pot.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_pot.f90#L115-L178) and notes the separate simplified HRU path in [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L162-L175).

For each HRU, the [HRU control routine](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L244-L245) first sets the daily albedo:

```fortran
!! calculate albedo for day
call albedo
```

Later the same routine [calls the evapotranspiration routines](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L305-L307), where the net-radiation terms are evaluated:

```fortran
!! compute evapotranspiration
call et_pot
call et_act
```
