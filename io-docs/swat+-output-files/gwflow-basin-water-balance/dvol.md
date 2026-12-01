---
description: "Change in groundwater storage during the reporting period"
---

# dvol

**Code reference:** `gw_hyd_grid_mo%chng` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_module.f90#L118)).

The net change in groundwater storage during the reporting period. It is accumulated from the daily after-storage minus before-storage values; it is not the total volume stored at the end of the period.

**Unit:** mm.

Monthly and yearly values sum the daily `vaft_grid - vbef_grid` differences across all simulation days (including `nyskip` warm-up years). Average-annual output divides their simulation sum by `real(time%nbyr)`, the configured simulation-year count, rather than `time%yrs_prt` ([daily accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L901); [yearly accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L921); [average-annual accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L941); [divisor](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1985)).

`vbef` is calculated at the start of the lateral-solution section after `gwflow_channel_exch` has already updated cell heads and storage ([checkpoint](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_simulate.f90#L308-L313); [channel update](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_channel_exch.f90#L102-L105)). Consequently, `dvol` excludes groundwater storage changes caused by `gw_sw` and `sw_gw`, and is not an untouched start-of-day to end-of-day storage change. See [vbef](vbef.md).

[Back to the longer-period basin water-balance schema](longer-period-basin-water-balance.md).
