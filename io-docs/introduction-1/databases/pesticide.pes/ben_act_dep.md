---
description: Depth of the active benthic layer
---

# ben\_act\_dep

**Code reference:** `pestdb(ip)%ben_act_dep` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pesticide_data_module.f90#L17)).

Used for burial and diffusion in channels ([`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_rtpest.f90#L193)), for resuspension, diffusion and burial in reservoirs ([`res_pest.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_pest.f90#L112-L125)), and for the initial channel benthic volume ([`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_hydsed_init.f90#L265)). Enter a positive value for simulated pesticides because it is a divisor.
