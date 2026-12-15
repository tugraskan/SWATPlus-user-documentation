---
description: Intended pointer to the heavy-metal initialization file (read and crosswalked, but not used in dev 5d5a7a53)
---

# hmet

**Code reference:** `sol_plt_ini(ii)%hmetc` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_module.f90#L135)).

Intended foreign key referencing [name](../hmet_hru.ini/name.md) in [**hmet\_hru.ini**](../hmet_hru.ini/). [`soil_plant_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soil_plant_init.f90#L47-L50) reads `hmetc`, and [`hru_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_read.f90#L109-L110) resolves it into `sol_plt_ini(isp_ini)%hmet`, which is never subsequently read.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
