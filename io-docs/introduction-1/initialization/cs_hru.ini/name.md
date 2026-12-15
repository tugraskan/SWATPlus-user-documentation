---
description: "Record name"
---

# name

**Code reference:** `cs_soil_ini(ics)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/constituent_mass_module.f90#L290)).

Name of the HRU general-constituent initialization set, read in [`cs_hru_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cs_hru_read.f90#L68). It is matched against [cs](../soil_plant.ini/cs.md) in [**soil\_plant.ini**](../soil_plant.ini/) during HRU setup in [`hru_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_read.f90#L123-L124) (reading the `cs` column of `soil_plant.ini` requires [event](../../basin-1/codes.bsn/event.md) in `codes.bsn` to be nonzero).
