---
description: "Groundwater exchange with reservoirs"
---

# reservoir

**Code reference:** `resv_grid` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L543)); `gw_hyd_grid_mo%resv` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L137)).

Signed groundwater exchange with reservoirs.

**Unit:** mm.

The daily diagnostic is summed over active cells and divided by the full basin area, then converted from m3 to mm. Monthly and yearly basin values sum these normalized daily diagnostics. Average-annual output divides the simulation accumulator by `real(time%nbyr)`, the configured simulation-year count, rather than `time%yrs_prt` or a separately counted set of reporting years.

Positive values indicate reservoir water entering groundwater; negative values indicate groundwater entering the reservoir ([producer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_reservoir.f90#L81)).

The routine visits the active neighbors of the reservoir cells and uses the difference between the configured reservoir elevation (`gw_state(res_cell)%elev`) and the neighbor's groundwater head. It computes a horizontal exchange using a connection length based on the smaller cell area (the bed thickness factor cancels in the exchange expression). A reservoir-to-cell exchange is set to zero if adding it to the running signed seepage total would exceed reservoir storage. Groundwater discharge is capped at the cell's available storage. The same signed net exchange is written to the reservoir's seepage term ([neighbor loop and exchange](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_reservoir.f90#L39-L86); [reservoir cell elevation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L1139); [reservoir seepage assignment](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_reservoir.f90#L212-L213)).

The basin accumulators are updated independently of whether daily output is enabled and ignore `nyskip` warm-up gating ([normalization and accumulation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L832); [average-annual divisor](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2286)).

[Back to the daily schema](daily-basin-water-balance.md) · [Back to the longer-period schema](longer-period-basin-water-balance.md).
