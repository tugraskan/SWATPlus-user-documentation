---
description: "Solute mass removed by saturation-excess discharge"
---

# sat_excess

**Code reference:** `sol_grid_satx`, `sol_grid_satx_mo(s)`, `sol_grid_satx_yr(s)`, and `sol_grid_satx_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1080-L1116); [monthly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L1663-L1682); [yearly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L2198-L2217); [average annual](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L2484-L2526)).

**Printed header value:** `sat_excess` ([daily header](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L240); [AA header](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_output.f90#L334)).

Solute mass removed from active cells (`stat == 1`) with saturation-excess discharge, recorded as a negative quantity in `kg` (`kg/yr` in `_aa`, divided by `real(time%nbyr)`). [`gwflow_satexcess`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_satexcess.f90#L89-L100) assigns the daily slot with `=`, replacing earlier events on the same cell within a day.

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
