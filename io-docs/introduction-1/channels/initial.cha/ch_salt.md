---
description: Intended salt-initialization pointer (read but not used in initial.cha in dev 5d5a7a53)
---

# salt

**Code reference:** `ch_init(ich)%salt` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L45)).

Intended salt-initialization pointer. SWAT+ dev (`5d5a7a53`) reads this `initial.cha` field but does not use its value afterward. Active channel salt initialization uses the salt pointer in `initial.cha_cs` ([`sd_channel_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_read.f90#L258-L264)).
