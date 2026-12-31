---
description: Residue decomposition coefficient
---

# rsd\_decomp

**Code reference:** `bsn_prm%rsdco` ([declaration](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_module.f90#L98), [read](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_read_prm.f90#L24)).

Fallback plant residue decomposition coefficient: the daily fraction of residue that decomposes under optimal moisture, temperature, C:N ratio, and C:P ratio (default `0.05`, range `0.02–0.1`; values `< 1.e-6` are reset to `0.05` in [`basin_prm_default.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/basin_prm_default.f90#L23)). Any plant in [**plants.plt**](../../databases/plants.plt/README.md) whose [plnt\_decomp](../../databases/plants.plt/plnt_decomp.md) is `< 1.e-6` inherits this value ([`plantparm_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L22)). Plants with their own value do not use it.

The plant coefficient drives the decay of residue within the soil layers with static soil carbon ([`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L171)) and of surface residue with the dynamic carbon model ([`cbn_surfrsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_surfrsd_decomp.f90#L115)):

$$\delta_r = c_{\text{rsd}}\,c_a\,f_{\text{cs}}$$

where $\delta_r$ is the daily residue decomposition fraction before it is limited to the range from [rsd\_decay](rsd_decay.md) to `1` (dimensionless), $c_{\text{rsd}}$ is the plant coefficient (dimensionless), $c_a$ is the residue C:N and C:P ratio factor (dimensionless), and $f_{\text{cs}}$ is the combined soil temperature and soil-water factor (dimensionless).

*(Note: with static soil carbon, surface residue does not use this coefficient, because [`rsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rsd_decomp.f90#L112-L115) replaces the calculated rate with `rsd_decay`. Calibrating `rsdco` also has no effect: plant values are filled in before calibration is applied, and [calibration](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L424-L426) changes only the basin value.)*
