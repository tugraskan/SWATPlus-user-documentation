---
description: "Calendar year"
---

# yr

**Code reference:** `time%yrc` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_module.f90#L21)).

Four-digit calendar year. In `hru_begsim_soil_prop`, it equals `time%yrc_start` from [`time_read`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_read.f90#L43); in `hru_endsim_soil_prop`, it is the calendar year of the final simulated day from [`time_control`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L88-L385).

This field has no physical unit in the output table.

[Back to the output table](README.md).
