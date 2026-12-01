---
description: "Groundwater discharge to wetlands"
---

# wetland

**Code reference:** `wetl_grid` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L596)); `gw_hyd_grid_mo%wetl` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_module.f90#L133)).

Groundwater entering wetlands from the aquifer, reported as a negative removal.

**Unit:** mm.

The daily diagnostic is summed over active cells and divided by the full basin area, then converted from m3 to mm. Monthly and yearly basin values sum these normalized daily diagnostics. Average-annual output divides the simulation accumulator by `real(time%nbyr)`, the configured simulation-year count, rather than `time%yrs_prt` or a separately counted set of reporting years.

The inspected wetland producer records only groundwater entering wetlands, with a negative sign. This component is not a two-way net exchange with wetlands ([producer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_wetland.f90#L85)).

Groundwater enters the wetland when groundwater head exceeds the wetland stage, which is HRU elevation plus ponded depth. The routine uses the head difference, bed conductivity, bed thickness, and the wetland area assigned to the connection, capped against available groundwater (note that the cell loop does not filter on `gw_state(cell_id)%stat == 1`, so connected non-interior cells can participate if linked). In the other direction, the routine accumulates a separate wetland-to-soil seepage volume. The wetland controller can reduce that volume further for soil saturation before subtracting it from wetland storage ([groundwater discharge](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_wetland.f90#L57-L89); [wetland-to-soil path](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_wetland.f90#L126-L143); [soil saturation adjustment](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wetland_control.f90#L108-L139)).

The basin accumulators are updated independently of whether daily output is enabled and ignore `nyskip` warm-up gating ([normalization and accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L885); [average-annual divisor](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1985)).

[Back to the daily schema](daily-basin-water-balance.md) · [Back to the longer-period schema](longer-period-basin-water-balance.md).
