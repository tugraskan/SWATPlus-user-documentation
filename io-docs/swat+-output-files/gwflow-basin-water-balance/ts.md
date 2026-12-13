---
description: "Groundwater flow-solution time step"
---

# ts

**Code reference:** `gw_time_step` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L8)); `num_ts` ([sub-stepping](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_lateral.f90#L34)).

The length of the groundwater flow-solution time step, in days (`num_ts = int(1./gw_time_step)` sub-steps per day in lateral flow). A daily output row can summarize multiple groundwater solution steps. The printed units row leaves this field as `---` ([units header](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L49)).

**Unit:** days.

This field appears in the daily file only; it is not a column in the monthly, yearly, or average-annual basin water-balance files.

[Back to the daily basin water-balance schema](daily-basin-water-balance.md).
