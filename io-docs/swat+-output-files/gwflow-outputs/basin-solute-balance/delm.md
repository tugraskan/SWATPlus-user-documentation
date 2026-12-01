---
description: "Net change in active-cell solute mass over the reporting period"
---

# delm

**Code reference:** `sol_grid_chng_mo(s)`, `sol_grid_chng_yr(s)`, and `sol_grid_chng_tt(s)` ([daily accumulation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1157-L1199); [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1489); [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1906); [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L2117-L2140)).

**Printed header value:** `delm` ([header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L464)).

Appears in `_mon`, `_yr`, and `_aa` (in place of daily `ts`, `mbef`, `maft`, and `error`). Sums daily `sol_grid_maft - sol_grid_mbef` across active interior cells (`gw_state(i)%stat == 1`) in `kg` for monthly and yearly rows, and divides the simulation sum by `real(time%nbyr)` (`kg/yr`) in `_aa` ([`nbyr_r`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1985)).

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
