---
description: "Groundwater flow-solution time step in the daily solute balance"
---

# ts

**Code reference:** `gw_time_step` ([daily writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1114), [reader](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L252)).

**Printed header value:** `ts` ([daily header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L239)).

Configured groundwater flow time step (`time_step` in `codes.gw`). Appears only in the daily basin solute balance file. Although `gw_time_step` is in days, the units line prints `---` ([daily units](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L244)).

**Type:** real (format `e13.4`). **Unit:** days (printed `---`).

[Back to the output table](../basin-solute-balance.md).
