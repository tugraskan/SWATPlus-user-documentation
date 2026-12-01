---
description: "Day of month"
---

# day

**Code reference:** `time%day_mo` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L25)).

Day of the month (`1–31`). In `hru_begsim_soil_prop`, it comes from the simulation start day parsed in [`time_read`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_read.f90#L33-L35); in `hru_endsim_soil_prop`, it is the day of the month on the final simulated day from [`time_control`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L163-L165).

This field has no physical unit in the output table.

[Back to the output table](README.md).
