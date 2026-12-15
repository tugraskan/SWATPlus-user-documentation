---
description: "Initial benthic-compartment value for each pathogen (not used in simulation in dev 5d5a7a53)"
---

# benthic

**Code reference:** `path_water_ini(ipathi)%benthic` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/constituent_mass_module.f90#L334)).

Initial benthic-compartment value for each pathogen, read in [`path_cha_res_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/path_cha_res_read.f90#L63) and copied directly into `res_benthic(ires)%path(ipath)` ([`res_initial.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_initial.f90#L121)) and `ch_benthic(ich)%path(ipath)` ([`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_hydsed_init.f90#L279-L280)). Neither `res_benthic%path` nor `ch_benthic%path` is subsequently read in simulation calculations.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
