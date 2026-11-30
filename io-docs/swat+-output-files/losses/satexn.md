---
description: Nitrate in saturation-excess surface runoff (unassigned in SWAT+ aa4179fe; always zero).
---

# satexn

**Code reference:** [`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L163), [`sim_initday.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sim_initday.f90#L110), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L877-L885)

Nitrate nitrogen (`NO3-N`) in saturation-excess flow.

**Unit:** `kg/ha` (`kg N/ha`).

*(Note: In SWAT+ `dev` (`aa4179fe`), `satexn` is always `0.000` across all four reporting levels and all four time periods.)*

The derived type field `output_losses%satexn` initializes to `0.` ([`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L163)), and [`sim_initday.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/sim_initday.f90#L110) resets the daily array `satexn(:) = 0.`, but no active producer assigns `satexn` or `hls_d(j)%satexn` ([`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L877-L885), [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L393-L401)). It is the last data column written by the `basin_ls_*`, `lsunit_ls_*`, and `hru-lte_ls_*` writers.
