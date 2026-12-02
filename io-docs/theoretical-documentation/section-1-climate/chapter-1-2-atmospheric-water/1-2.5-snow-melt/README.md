# 1:2.5 Snow Melt

Snow melt is controlled by the air and snow pack temperature, the seasonal melting rate, and the areal coverage of snow. Snow melt is added to rainfall in calculations of runoff and percolation, while rainfall erosivity is computed using rainfall alone so that the kinetic energy of snow melt is excluded. When sub-daily time steps are active, daily snow melt is distributed uniformly across all time steps of the day:

* [1:2.5.1 Snow Pack Temperature](1-2.5.1-snow-pack-temperature/README.md)

See **Source Code Implementation** below for the SWAT+ snow-melt dispatch routines and simplified HRU path.

## Source Code Implementation

Snow melt is added to effective precipitation (`precip_eff = precip_eff + snomlt`) in calculations of runoff and percolation. When SWAT+ calculates erosion in [`ero_eiusle.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_eiusle.f90#L53-L59), it uses `w%precip`, so the kinetic energy of snow melt is excluded from rainfall erosivity. In [`sq_snom.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_snom.f90#L63-L87), when sub-daily steps are active (`time%step > 1`), snow melt is distributed uniformly across all time steps of the day (`w%ts(:) = w%ts(:) + snomlt / time%step`).

**LTE HRU path:** [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L131) uses a simplified melt formula (`4.57 * tave`) rather than the standard HRU snow-pack temperature and melt-factor equations documented in [1:2.5.1 Snow Pack Temperature](1-2.5.1-snow-pack-temperature/README.md).
