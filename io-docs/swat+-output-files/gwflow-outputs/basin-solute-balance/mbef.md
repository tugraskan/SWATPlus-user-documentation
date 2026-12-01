---
description: "Active-cell solute mass before daily transport"
---

# mbef

**Code reference:** `sol_grid_mbef` ([sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1111), [daily writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1148), [checkpoint](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_simulate.f90#L329-L337)).

**Printed header value:** `mbef` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L328)).

Sum of dissolved solute mass across all interior active cells (`gw_state(i)%stat == 1`) at the start-of-solve checkpoint, converted from `g` to `kg` by dividing by `1000`. Appears only in `gwflow_basin_sol_<solute>_day.txt`.

**Type:** real (format `e13.4`). **Unit:** kg.

[Back to the output table](../basin-solute-balance.md).
