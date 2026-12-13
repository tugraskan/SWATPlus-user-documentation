---
description: "Initial biomass"
---

# bioms

**Code reference:** `transpl(ic)%bioms` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/plant_data_module.f90#L148), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/plant_transplant_read.f90#L43)).

Initial dry plant biomass (`kg/ha`, struct default `0.0`) at transplanting. In [`mgt_transplant.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_transplant.f90#L32), SWAT+ assigns `pl_mass(j)%tot(ipl)%m = bioms`, initializes total N mass ([`#L40`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_transplant.f90#L40)), and partitions the mass into root, seed, leaf, and stem pools ([`#L56-L58`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/mgt_transplant.f90#L56-L58)).
