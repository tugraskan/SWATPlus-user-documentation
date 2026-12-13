---
description: "Object type"
---

# ob_typ

**Code reference:** `ob(icmd)%typ` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L338)).

Object type string from connectivity (`chandeg.con`). Because [`command.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L415) invokes `flow_dur_curve` only when `ob(icmd)%typ == "chandeg"`, every row printed in `flow_duration_curve.out` writes `"chandeg"` ([`flow_dur_curve.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/flow_dur_curve.f90#L145)).

This field has no physical unit in the output table.

This field belongs to a fixed end-of-simulation report rather than the standard daily/monthly/yearly/average-annual series.

[Back to the output table](README.md).
