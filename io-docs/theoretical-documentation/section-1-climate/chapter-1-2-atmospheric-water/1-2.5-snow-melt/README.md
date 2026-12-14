# 1:2.5 Snow Melt

Snow melt is controlled by the air and snow pack temperature, the seasonal melting rate, and the areal coverage of snow. Snow melt is added to rainfall in calculations of runoff and percolation, while rainfall erosivity is computed using rainfall alone so that the kinetic energy of snow melt is excluded. When sub-daily time steps are active, daily snow melt is distributed uniformly across all time steps of the day:

* [1:2.5.1 Snow Pack Temperature](1-2.5.1-snow-pack-temperature/README.md)

See **Source Code Implementation** below for the SWAT+ snow-melt dispatch routines and simplified HRU path.

### Source Code Implementation

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L266-L267) calls the snow-melt routine once per day for each standard HRU:

[`hru_control.f90#L266-L267`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L266-L267)

```fortran
        !! compute snow melt
        call sq_snom
```

Within [`sq_snom.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_snom.f90#L63-L87), melt is added to effective precipitation used for runoff and percolation, and when sub-daily steps are active (`time%step > 1`) it is divided equally among the time steps of the day. Daily rainfall erosivity in [`ero_eiusle.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_eiusle.f90#L53-L59) uses `w%precip`, which melt does not change, so the kinetic energy of snow melt is excluded. Sub-daily splash erosion likewise reads the station's rainfall array rather than the HRU array that receives melt ([`ero_ovrsed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ovrsed.f90#L133-L135)).

**LTE HRU path:** HRU-LTE does not call the routine above. It adds precipitation to the snow store when the average air temperature is below 0 °C ([`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L123-L127)). Otherwise it uses a fixed melt factor, limited to the snow in storage ([`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L131-L137)), instead of the snow-pack temperature and melt-factor equations in [1:2.5.1 Snow Pack Temperature](1-2.5.1-snow-pack-temperature/README.md):

[`hru_lte_control.f90#L130-L131`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L130-L131)

```fortran
            ! IF ave temp > 0  compute runoff
            snowmelt = 4.57 * tave
```
