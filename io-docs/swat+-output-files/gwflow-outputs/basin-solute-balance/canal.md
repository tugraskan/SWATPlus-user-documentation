---
description: "Solute exchange between groundwater and canals"
---

# canal

**Code reference:** `sol_grid_canl`, `sol_grid_canl_mo(s)`, `sol_grid_canl_yr(s)`, and `sol_grid_canl_tt(s)` ([daily](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1129-L1152); [monthly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1499); [yearly](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L1916); [average annual](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L2134-L2150)).

**Printed header value:** `canal` ([daily header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L331); [AA header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_output.f90#L467)).

Net canal-groundwater solute mass exchange across active interior cells (`stat == 1`) in `kg` (`kg/yr` in `_aa`, divided by `real(time%nbyr)`). Only `gwflow_canal_div` and `gwflow_canal_ext` run in `aa4179fe` because `gw_chan_canl_info(:)%ncanal` remains `0` ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_read.f90#L1308-L1324); [Diversion canal solute](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_canal_div.f90#L136-L185); [External canal solute](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/gwflow_canal_ext.f90#L104-L138)). Outflow (`Q < 0`) tests `solmass(s) > mass` on negative `solmass(s)`.

**Type:** real (format `e13.4`). **Unit:** kg (`kg/yr` in `_aa`).

[Back to the output table](../basin-solute-balance.md).
