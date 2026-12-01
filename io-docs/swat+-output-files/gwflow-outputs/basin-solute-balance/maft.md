---
description: "Active-cell solute mass after daily transport"
---

# maft

**Code reference:** `sol_grid_maft` ([sum](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1112), [daily writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1148), [checkpoint](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_simulate.f90#L448-L455)).

**Printed header value:** `maft` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L328)).

Sum of dissolved solute mass across all interior active cells (`gw_state(i)%stat == 1`) after lateral transport and reaction updates, converted from `g` to `kg` by dividing by `1000`. Appears only in `gwflow_basin_sol_<solute>_day.txt`.

**Type:** real (format `e13.4`). **Unit:** kg.

[Back to the output table](../basin-solute-balance.md).
