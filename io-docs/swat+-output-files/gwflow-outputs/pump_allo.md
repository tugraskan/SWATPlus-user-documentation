---
description: "Groundwater pumping for HRU irrigation"
---

# pump_allo

**Code reference:** `gw_hyd_ss(i)%ppag` for daily cell output ([daily writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1191-L1216)).

Cell pumping removals are negative. The daily per-cell diagnostic is assigned for each request, while period arrays add requests, so summing the printed daily cell values need not reproduce period results when a cell serves repeated requests. In SWAT+ dev (`9ad57fee`), `gwflow_pump_allo` has no callers (`case ("gwf")` in [`wallo_withdraw.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_withdraw.f90#L126-L129) is empty and the `gwflow_simulate` call is commented out at [`gwflow_simulate.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_simulate.f90#L109)), so `pump_allo` remains `0` even when groundwater water-allocation sources are configured.

Before dev commit 14bb35b (including `aa4179fe`), separate HRU pumping reports (`gwflow_hru_pump_*`) also used the name `pump_allo`; SWAT+ dev removed them.

**Unit:** m3/day for this cell report's flux fields.

**Period treatment:** daily rows print the daily cell diagnostic. Monthly rows divide the separate `gw_hyd_ss_mo` array by `time%day_mo`; yearly rows divide `gw_hyd_ss_yr` by `time%day_end_yr`. Average-annual rows sum yearly daily means and divide by `real(time%nbyr)`, giving equal weight to yearly means rather than pooling every simulated day. These rates are not the mm basin totals. See [monthly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1327-L1347), [yearly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1768-L1787), and [average annual](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L2311-L2337).

The period arrays have their own producers and known gaps; they cannot all be reconstructed by summing daily rows. See the [family table](README.md).

[Back to the cell water-balance schema](cell-water-balance.md).
