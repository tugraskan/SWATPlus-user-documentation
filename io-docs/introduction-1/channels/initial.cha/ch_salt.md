---
description: Intended salt-initialization pointer (read but not used in initial.cha in dev 9ad57fee)
---

# salt

**Code reference:** `ch_init(ich)%salt` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/channel_data_module.f90#L45)).

Intended salt-initialization pointer. SWAT+ dev (`9ad57fee`) reads this `initial.cha` field but does not use its value afterward. Active channel salt initialization uses the salt pointer in `initial.cha_cs` ([`sd_channel_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_channel_read.f90#L258-L264)).
