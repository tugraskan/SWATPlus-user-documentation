---
description: "Groundwater pumping for allocation demand"
---

# pump_allo

**Code reference:** `ppag_grid` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L591)); `gw_hyd_grid_mo%ppag` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_module.f90#L128)).

Groundwater pumping diagnostic from the water-allocation path.

**Unit:** mm.

*(Note: In SWAT+ `dev` (`aa4179fe`), this column always reports `0` across all reporting periods because `gwflow_pump_allo` has no callers in the codebase).* `case ("gwf")` in [`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_withdraw.f90#L126-L129) is empty and [`gwflow_simulate.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_simulate.f90#L108-L109) notes the intended call only in a comment, so `gw_hyd_ss%ppag` remains at `0`.

Inside the dormant [`gwflow_pump_allo.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_pump_allo.f90#L94-L96) routine, irrigation withdrawals are assigned (`=`) with a negative sign (overwriting rather than accumulating repeated requests for the same cell, [`#L220`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_pump_allo.f90#L220)).

The basin writer sums `gw_hyd_ss%ppag` over active cells, divides by `bsn%area_tot_ha * 10000`, converts m3 to mm, accumulates daily values into monthly/yearly/average-annual totals regardless of `pco%nyskip` or whether daily output is enabled, and divides average-annual output by `real(time%nbyr)` ([normalization and accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L880); [average-annual divisor](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1985)).

[Back to the daily schema](daily-basin-water-balance.md) · [Back to the longer-period schema](longer-period-basin-water-balance.md).
