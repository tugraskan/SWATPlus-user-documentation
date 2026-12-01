---
description: "Groundwater flow-solution time step in the daily solute balance"
---

# ts

**Code reference:** `gw_time_step` ([daily writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1147), [reader](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_read.f90#L253)).

**Printed header value:** `ts` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L328)).

Configured groundwater flow time step (`time_step` in `codes.gw`). Appears only in the daily basin solute balance file. Although `gw_time_step` is in days, the units line prints `---` ([daily units](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L333)).

**Type:** real (format `e13.4`). **Unit:** days (printed `---`).

[Back to the output table](../basin-solute-balance.md).
