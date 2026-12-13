---
description: Code for printing monthly output
---

# monthly

**Code reference:** `pco%<obj>%m` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_module.f90#L142)).

Character flag (`"y"` = yes, `"n"` = no; Fortran struct default: `"n"`) controlling monthly output for each object row in `print.prt` (after `nyskip` warm-up years).

For the legacy carbon rows `hru_cb` and `hru_cb_vars`, `"l"` writes the same monthly output as `"y"` plus per-layer rows ([`command.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L541-L560), [`soil_nutcarb_write_historical.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/soil_nutcarb_write_historical.f90#L48-L70)). On SWAT+ main it also turned on the extra carbon diagnostic files; on dev those are controlled only by [cbn\_diag\_int](../../carbon/carbon.bsn/cbn_diag_int.md) in `carbon.bsn`. In GWFlow overrides, `gwflow_flux` does not enable output via the monthly column; `gwflow_heat` does, writing `gwflow_basin_heat_mon.txt` ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_read.f90#L285-L305)).
