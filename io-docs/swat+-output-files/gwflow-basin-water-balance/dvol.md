---
description: "Change in groundwater storage during the reporting period"
---

# dvol

**Code reference:** `gw_hyd_grid_mo%chng` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L123)).

The net change in groundwater storage during the reporting period. It is accumulated from the daily after-storage minus before-storage values; it is not the total volume stored at the end of the period.

**Unit:** mm.

Monthly and yearly values sum the daily `vaft_grid - vbef_grid` differences across all simulation days (including `nyskip` warm-up years). Average-annual output divides their simulation sum by `real(time%nbyr)`, the configured simulation-year count, rather than `time%yrs_prt` ([daily accumulation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L849); [yearly accumulation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L869); [average-annual accumulation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L889); [divisor](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L2286)).

In SWAT+ dev (`9ad57fee`), channel exchange (`gw_sw`, `sw_gw`) enters the cell source/sink total used by the head solution, so `dvol` includes it ([solver source/sink sum](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_simulate.f90#L201-L210)). Before dev commit 14bb35b (including `aa4179fe`), channel exchange changed heads before the `vbef` checkpoint and was missing from `dvol`. See [vbef](vbef.md).

[Back to the longer-period basin water-balance schema](longer-period-basin-water-balance.md).
