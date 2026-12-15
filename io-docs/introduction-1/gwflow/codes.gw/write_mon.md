---
description: "Write monthly GWFlow balance output (1 = on)"
---

# write_mon

**Code reference:** `gwflag_mon` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L10), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L254)).

1 writes the monthly basin water-balance output (`gwflow_basin_wb_mon.txt`); 0 does not. Heat and solute balances follow the same setting ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L271-L275)). In SWAT+ dev (`5d5a7a53`), the cell-level files are controlled only by the `gwflow_cell` row in `print.prt`, not by this setting.

If `print.prt` has a `gwflow_wb` row, that row replaces all four `write_*` settings; `gwflow_heat` and `gwflow_solute` rows likewise control the heat and solute balances ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L263-L300)).
