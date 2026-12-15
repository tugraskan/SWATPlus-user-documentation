---
description: "Record name"
---

# name

**Code reference:** `path_soil_ini(ipathi)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/constituent_mass_module.f90#L290)).

Name of the HRU pathogen initialization set, read in [`path_hru_aqu_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/path_hru_aqu_read.f90#L56). It is matched against [path](../soil_plant.ini/path.md) in [**soil\_plant.ini**](../soil_plant.ini/) during HRU setup in [`hru_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_read.f90#L102-L103).
