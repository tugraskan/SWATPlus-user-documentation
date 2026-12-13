---
description: "Initial water-compartment value for each pathogen (not used in simulation in dev 9ad57fee)"
---

# water

**Code reference:** `path_water_ini(ipathi)%water` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/constituent_mass_module.f90#L333)).

Initial water-compartment value for each pathogen, read in [`path_cha_res_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_cha_res_read.f90#L63) and copied directly into `res_water(ires)%path(ipath)` ([`res_initial.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_initial.f90#L120)) and `ch_water(ich)%path(ipath)` ([`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_hydsed_init.f90#L279-L280)). Neither `res_water%path` nor `ch_water%path` is subsequently read in simulation calculations.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
