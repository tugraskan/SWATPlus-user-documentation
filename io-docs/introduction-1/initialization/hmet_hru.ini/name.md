---
description: "Record name (read and crosswalked, but not used in simulation in dev 5d5a7a53)"
---

# name

**Code reference:** `hmet_soil_ini(ihmeti)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/constituent_mass_module.f90#L290)).

Name of the HRU heavy-metal initialization set, read in [`hmet_hru_aqu_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hmet_hru_aqu_read.f90#L57). [`hru_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_read.f90#L109-L110) matches it against [hmet](../soil_plant.ini/hmet.md) in [**soil\_plant.ini**](../soil_plant.ini/) to set `sol_plt_ini(isp_ini)%hmet`, which is never subsequently read.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
