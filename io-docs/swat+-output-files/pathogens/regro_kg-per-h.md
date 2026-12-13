---
description: "Regrowth component with no identified producer"
---

# regro_kg/h

**Code reference:** `hpath_bal(j)%path(ipath)%regro` ([`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_ls_pathogen_module.f90#L16)).

No active producer exists for this separate regrowth component in SWAT+ `dev` (`9ad57fee`); it retains its declared zero default (`0.`). Net regrowth instead appears as a negative value in [decay_kg/h](decay_kg-per-h.md). Before dev `bcd424a` this position had no printed heading.

**Unit:** unresolved. The printed heading says `kg/h`, the balance declaration says `kg/ha`, and the underlying constituent state is annotated `cfu`. The inspected code does not establish a consistent conversion between these bases; do not read the printed suffix as a verified per-hour rate.

With no producer it prints `0` in every file. See the [family table](README.md) for the `hru_path_aa.csv` format warning.

[Back to the output table](README.md).
