---
description: "Groundwater storage after the daily balance"
---

# vaft

**Code reference:** `vaft_grid` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L160)).

Groundwater storage after the daily lateral-flow and source/sink solution ([end-of-day calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_simulate.f90#L421-L425)), summed across active groundwater cells (`gw_state%stat == 1`) and converted to an equivalent depth over `bsn%area_tot_ha * 10000` ([normalization](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L819)).

**Unit:** mm.

This field appears in the daily file only; it is not a column in the monthly, yearly, or average-annual basin water-balance files.

[Back to the daily basin water-balance schema](daily-basin-water-balance.md).
