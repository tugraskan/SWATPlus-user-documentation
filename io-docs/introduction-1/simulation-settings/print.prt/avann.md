---
description: Code for printing average annual output
---

# avann

**Code reference:** `pco%<obj>%a` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_module.f90#L144)).

Character flag (`"y"` = yes, `"n"` = no; Fortran struct default: `"n"`) controlling average-annual output at the end of the simulation (averaged over `time%yrs_prt` after `nyskip` warm-up years).

Legacy carbon rows `hru_cb` and `hru_cb_vars` have no average-annual writer call in [`command.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L542-L561), though any non-`"n"` value on `hru_cb` triggers the legacy end-of-simulation soil snapshot ([`command.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L532-L540)).
