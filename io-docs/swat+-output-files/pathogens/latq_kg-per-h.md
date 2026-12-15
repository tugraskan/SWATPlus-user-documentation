---
description: "Lateral-flow component with no identified producer"
---

# latq_kg/h

**Code reference:** `hpath_bal(j)%path(ipath)%latq` ([`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_ls_pathogen_module.f90#L12); [`hru_pathogen_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_pathogen_output.f90#L35)).

Pathogen in lateral flow. No active producer exists for `latq` in SWAT+ `dev` (`5d5a7a53`), so it always prints `0`. The period operators carry it ([`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_ls_pathogen_module.f90#L77-L109)), so a future producer would accumulate.

**Unit:** unresolved. The printed heading says `kg/h`, the balance declaration says `kg/ha`, and the underlying constituent state is annotated `cfu`. The inspected code does not establish a consistent conversion between these bases; do not read the printed suffix as a verified per-hour rate.

With no producer it prints `0` in every file. See the [family table](README.md) for the `hru_path_aa.csv` format warning.

[Back to the output table](README.md).
