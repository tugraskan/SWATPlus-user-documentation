---
description: "Saturation-excess groundwater discharge"
---

# sat_excess

**Code reference:** `satx_grid` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L535)); `gw_hyd_grid_mo%satx` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L128)).

Groundwater released as saturation-excess flow.

**Unit:** mm.

The daily diagnostic is summed over active cells and divided by the full basin area, then converted from m3 to mm. Monthly and yearly basin values sum these normalized daily diagnostics. Average-annual output divides the simulation accumulator by `real(time%nbyr)`, the configured simulation-year count, rather than `time%yrs_prt` or a separately counted set of reporting years.

Negative values represent groundwater transferred to channels as saturation excess. The producer assigns the per-cell diagnostic (`=`) rather than adding to it, so repeated qualifying calls for a cell replace its previous diagnostic ([producer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_satexcess.f90#L48-L51)).

The basin accumulators are updated independently of whether daily output is enabled ([normalization and accumulation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L824); [average-annual divisor](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2286)).

The producer also adds (`+`) each saturation-excess event to separate monthly and yearly cell accumulators. The cell files divide those accumulators by their period day counts. The basin files sum the normalized daily values, which use the last stored daily value per cell. If the same cell qualifies repeatedly, converting the cell rates back to volumes can give a different total ([event bookkeeping](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_satexcess.f90#L51-L53); [basin daily accumulation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L854); [monthly cell division](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1334); [yearly cell division](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1774)).

[Back to the daily schema](daily-basin-water-balance.md) · [Back to the longer-period schema](longer-period-basin-water-balance.md).
