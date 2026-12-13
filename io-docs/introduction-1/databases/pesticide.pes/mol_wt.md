---
description: Molecular weight to calculate mixing velocity
---

# mol\_wt

**Code reference:** `pestdb(ip)%mol_wt` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pesticide_data_module.f90#L14)).

**Current use:** sets the water–sediment mixing velocity in channels and reservoirs, proportional to `mol_wt^(−0.6666)` ([`sd_hydsed_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sd_hydsed_init.f90#L268), [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_initial.f90#L113-L114)), and converts parent mass to metabolite mass ([`pest_decay.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pest_decay.f90#L62-L63)). Do not leave it at 0 for a pesticide that is simulated.

SWAT+ dev before `5698db0` (including `aa4179fe`) set the reservoir mixing velocity to `mol_wt × porosity`, which increased with molecular weight.
