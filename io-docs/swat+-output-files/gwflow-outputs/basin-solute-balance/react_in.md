---
description: "Solute mass produced by chemical reactions"
---

# react_in

**Code reference:** `sol_grid_rcti`, `sol_grid_rcti_mo(s)`, `sol_grid_rcti_yr(s)`, and `sol_grid_rcti_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1119-L1150); [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1494); [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1911); [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L2124-L2145)).

**Printed header value:** `react_in` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L330); [AA header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L465)).

Positive reaction mass (`mass_rct(s) > 0`) summed over active interior cells (`stat == 1`), scaled by `gw_trans_time_step / gwsol_sorb(s)` and converted from `g` to `kg` ([Reaction law](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_chem.f90#L41-L168); [Accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_solute.f90#L140-L143)). Monthly and yearly rows report period sums (`kg`); `_aa` divides by `real(time%nbyr)` (`kg/yr`).

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
