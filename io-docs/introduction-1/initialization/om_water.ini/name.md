---
description: Name of water and nutrient initialization
---

# name (om\_water.ini)

**Code reference:** `om_init_name(ichi)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L93)).

Name of the organic-mineral water initialization record, read in [`om_water_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/om_water_init.f90#L54). It is matched against the `org_min` field in [**initial.res**](../../reservoirs/initial.res/) for reservoirs ([`res_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_read.f90#L86)) and wetlands ([`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wet_initial.f90#L54)), and in [**initial.cha**](../../channels/initial.cha/) for SWAT-DEG channels ([`sd_channel_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_read.f90#L232)).
