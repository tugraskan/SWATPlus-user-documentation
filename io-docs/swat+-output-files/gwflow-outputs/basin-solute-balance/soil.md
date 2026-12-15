---
description: "Solute mass transferred from groundwater to soil (always 0 in 5d5a7a53)"
---

# soil

**Code reference:** `sol_grid_soil`, `sol_grid_soil_mo(s)`, `sol_grid_soil_yr(s)`, and `sol_grid_soil_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1080-L1116); [monthly](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1663-L1682); [yearly](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2198-L2217); [average annual](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2484-L2526)).

**Printed header value:** `soil` ([daily header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L240); [AA header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L334)).

In SWAT+ dev (`5d5a7a53`), this column is always `0` across all reporting periods (`_day`, `_mon`, `_yr`, `_aa`). Although `gwflow_soil` distributes water to HRU soil layers, local `solmass` stays `0` and `gw_sol_ss(:)%solute(:)%soil` has no writer ([`gwflow_soil.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_soil.f90#L24); [soil solute loop](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_soil.f90#L111-L116)).

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
