---
description: "Sorption mass adjustment in the groundwater solute balance"
---

# sorption

**Code reference:** `sol_grid_sorb`, `sol_grid_sorb_mo(s)`, `sol_grid_sorb_yr(s)`, and `sol_grid_sorb_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1122-L1151); [sign flip](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1134); [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1495); [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1912); [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L2127-L2146)).

**Printed header value:** `sorption` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L330); [AA header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L466)).

Difference between unretarded and retarded mass changes in [`gwflow_solute`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_solute.f90#L102-L112), negated by `sol_grid_sorb = sol_grid_sorb * (-1)` before printing and period accumulation so solute sorbing onto aquifer solids during a net solute gain appears negative. Omitted from the daily `error` numerator ([`gwflow_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1138-L1142)). Monthly and yearly rows report period sums (`kg`); `_aa` divides by `real(time%nbyr)` (`kg/yr`).

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
