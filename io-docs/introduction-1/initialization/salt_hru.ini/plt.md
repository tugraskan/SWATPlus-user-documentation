---
description: Intended initial plant salt values (read but not used in dev 5d5a7a53)
---

# plt

**Code reference:** `salt_soil_ini(isalti)%plt` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/constituent_mass_module.f90#L292)).

Array of `cs_db%num_salts + 5` values allocated and read in [`salt_hru_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/salt_hru_read.f90#L51-L71). It is never read in [`salt_hru_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/salt_hru_init.f90#L44-L69) or any simulation routine.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
