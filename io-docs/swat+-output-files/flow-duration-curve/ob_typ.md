---
description: "Object type"
---

# ob_typ

**Code reference:** `ob(icmd)%typ` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L338)).

Object type string from connectivity (`chandeg.con`). Because [`command.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L415) invokes `flow_dur_curve` only when `ob(icmd)%typ == "chandeg"`, every row printed in `flow_duration_curve.out` writes `"chandeg"` ([`flow_dur_curve.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/flow_dur_curve.f90#L145)).

This field has no physical unit in the output table.

This field belongs to a fixed end-of-simulation report rather than the standard daily/monthly/yearly/average-annual series.

[Back to the output table](README.md).
