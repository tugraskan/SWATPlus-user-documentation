---
description: Minimum daily residue decay
---

# rsd\_decay

**Code reference:** `bsn_prm%decr_min` ([declaration](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_module.f90#L120), [read](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_read_prm.f90#L24)).

Minimum daily residue decay fraction (default `0.01`, range `0–0.05`; values `< 1.e-6`, including `0`, are reset to `0.01` in [`basin_prm_default.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L40)).

It is a lower bound on the daily residue decomposition fraction for:

* residue within the soil layers with static soil carbon ([carbon](../codes.bsn/carbon.md) = `0`, [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L172)), and
* surface residue with the dynamic carbon model (`carbon` = `2`, [`cbn_surfrsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_surfrsd_decomp.f90#L116)).

*(Note: with static soil carbon, **surface** residue decays at exactly this rate, not merely at least this rate. [`rsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rsd_decomp.f90#L112-L115) calculates a rate from the plant coefficient, residue composition, temperature and moisture, then replaces it with `rsd_decay`.)*
