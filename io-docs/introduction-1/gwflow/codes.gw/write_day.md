---
description: "Write daily GWFlow balance output (1 = on)"
---

# write_day

**Code reference:** `gwflag_day` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_module.f90#L9), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L253)).

1 writes the daily basin water-balance output (`gwflow_basin_wb_day.txt`); 0 does not. Heat and solute balances follow the same setting ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L271-L275)). In SWAT+ dev (`9ad57fee`), the cell-level files are controlled only by the `gwflow_cell` row in `print.prt`, not by this setting. The channel hydrograph-separation output `gwflow_chan_hydsep_day.txt` no longer depends on it: SWAT+ dev writes that file whenever GWFlow is active ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L2476-L2489)).

If `print.prt` has a `gwflow_wb` row, that row replaces all four `write_*` settings; `gwflow_heat` and `gwflow_solute` rows likewise control the heat and solute balances ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L263-L300)).
