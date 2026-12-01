---
description: "Groundwater storage after the daily balance"
---

# vaft

**Code reference:** `vaft_grid` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_module.f90#L155)).

Groundwater storage after the daily lateral-flow and source/sink solution ([end-of-day calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_simulate.f90#L434-L438)), summed across active groundwater cells (`gw_state%stat == 1`) and converted to an equivalent depth over `bsn%area_tot_ha * 10000` ([normalization](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L871)).

**Unit:** mm.

This field appears in the daily file only; it is not a column in the monthly, yearly, or average-annual basin water-balance files.

[Back to the daily basin water-balance schema](daily-basin-water-balance.md).
