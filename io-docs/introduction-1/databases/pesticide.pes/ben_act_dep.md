---
description: Depth of the active benthic layer
---

# ben\_act\_dep

**Code reference:** `pestdb(ip)%ben_act_dep` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pesticide_data_module.f90#L17)).

Used for burial and diffusion in channels ([`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/ch_rtpest.f90#L193)), for resuspension, diffusion and burial in reservoirs ([`res_pest.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_pest.f90#L112-L125)), and for the initial channel benthic volume ([`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_hydsed_init.f90#L265)). Enter a positive value for simulated pesticides because it is a divisor.
