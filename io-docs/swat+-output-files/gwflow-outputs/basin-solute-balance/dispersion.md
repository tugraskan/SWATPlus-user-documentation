---
description: "Net lateral dispersive solute exchange across cell faces"
---

# dispersion

**Code reference:** `sol_grid_disp`, `sol_grid_disp_mo(s)`, `sol_grid_disp_yr(s)`, and `sol_grid_disp_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1080-L1116); [monthly](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1663-L1682); [yearly](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2198-L2217); [average annual](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L2484-L2526)).

**Printed header value:** `dispersion` ([daily header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L240); [AA header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L334)).

Net lateral dispersive solute exchange summed across active interior cells (`stat == 1`), scaled by `gw_trans_time_step / gwsol_sorb(s)` and converted from `g` to `kg` ([Dispersive flux](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_solute.f90#L80-L93); [Storage](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_solute.f90#L138-L139)). For `stat == 2` boundary neighbors, `gwflow_solute` sets `cnew = 0.` after each transport substep, zeroing boundary concentration ([`gwflow_solute.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_solute.f90#L173-L176)). Monthly and yearly rows report period sums (`kg`); `_aa` divides by `real(time%nbyr)` (`kg/yr`).

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
