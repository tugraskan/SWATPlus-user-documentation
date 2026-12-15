---
description: "Initial biomass"
---

# bioms

**Code reference:** `transpl(ic)%bioms` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_data_module.f90#L149), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_transplant_read.f90#L43)).

Initial dry plant biomass (`kg/ha`, struct default `0.0`) at transplanting. In [`mgt_transplant.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_transplant.f90#L32), SWAT+ assigns `pl_mass(j)%tot(ipl)%m = bioms`, initializes total N mass ([`#L40`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_transplant.f90#L40)), and partitions the mass into root, seed, leaf, and stem pools ([`#L56-L58`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_transplant.f90#L56-L58)).
