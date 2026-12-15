---
description: Code for printing yearly output
---

# yearly

**Code reference:** `pco%<obj>%y` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_module.f90#L143)).

Character flag (`"y"` = yes, `"n"` = no; Fortran struct default: `"n"`) controlling yearly output for each object row in `print.prt` (after `nyskip` warm-up years).

For the legacy carbon rows `hru_cb` and `hru_cb_vars`, `"l"` writes the same yearly output as `"y"` plus per-layer rows ([`command.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L542-L561), [`soil_nutcarb_write_historical.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soil_nutcarb_write_historical.f90#L48-L70)). On SWAT+ main it also turned on the extra carbon diagnostic files; on dev those are controlled only by [cbn\_diag\_int](../../carbon/carbon.bsn/cbn_diag_int.md) in `carbon.bsn`. For `gwflow_flux`, this column contributes to the group switch rather than selecting yearly output independently; `gwflow_pump` is still accepted but has no effect in SWAT+ dev (`5d5a7a53`) ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L301-L305)).
