---
description: "Unmet groundwater pumping demand"
---

# pump_def

**Code reference:** `ppdf_grid` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L540)); `gw_hyd_grid_mo%ppdf` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L134)).

Groundwater pumping demand that could not be met. It is reported separately from the amount actually pumped and is excluded from the daily water-balance `error` signed flux sum.

**Unit:** mm.

*(Note: In SWAT+ `dev` (`9ad57fee`), this column always reports `0` across all reporting periods because `gwflow_pump_allo` has no callers in the codebase).* `case ("gwf")` in [`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_withdraw.f90#L126-L129) is empty, so `gw_hyd_ss%ppdf` remains at `0`.

Inside the dormant [`gwflow_pump_allo.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_pump_allo.f90#L102-L103) routine, unmet demand is assigned (`=`) as a nonnegative value (overwriting rather than accumulating repeated requests for the same cell, [`#L228`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_pump_allo.f90#L227)).

The basin writer sums `gw_hyd_ss%ppdf` over active cells, divides by `bsn%area_tot_ha * 10000`, converts m3 to mm, accumulates daily values into monthly/yearly/average-annual totals regardless of `pco%nyskip` or whether daily output is enabled, and divides average-annual output by `real(time%nbyr)` ([normalization and accumulation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L829); [average-annual divisor](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L2286)).

[Back to the daily schema](daily-basin-water-balance.md) · [Back to the longer-period schema](longer-period-basin-water-balance.md).
