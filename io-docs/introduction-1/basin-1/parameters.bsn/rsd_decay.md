---
description: Minimum daily residue decay
---

# rsd\_decay

**Code reference:** `bsn_prm%decr_min` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_module.f90#L120), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_read_prm.f90#L24)).

Minimum daily residue decay fraction (default `0.01`, range `0–0.05`; values `< 1.e-6` are reset to `0.01` in [`basin_prm_default.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_prm_default.f90#L40)).

Enforced as a lower bound on the daily residue decomposition fraction (`decr = max(decr_min, decr)`) in [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/nut_nminrl.f90#L172), [`rsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/rsd_decomp.f90#L113), and [`cbn_surfrsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cbn_surfrsd_decomp.f90#L118).
