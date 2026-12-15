---
description: Initial plant biomass
---

# bm\_init

**Code reference:** `pcomdb(icom)%pl(iplt)%bioms` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_data_module.f90#L131), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/readpcom.f90#L69)).

Initial dry plant biomass (`kg/ha`, default `0.0`, historical range `0.0–1000.0`). In [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_init.f90#L314), SWAT+ assigns this value directly to `pl_mass(j)%tot(ipl)%m` and computes initial total plant N and P mass from the maturity-dependent plant N and P fractions ([`plant_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_init.f90#L323-L330)). When [lc\_status](lc_status.md) is `"y"`, total biomass is partitioned into root, seed, leaf, and stem pools ([`plant_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_init.f90#L342-L359)).
