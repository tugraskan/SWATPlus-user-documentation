---
description: "Plant-application component with no identified producer"
---

# applt_kg/h

**Code reference:** `hpath_bal(j)%path(ipath)%apply_plt` ([`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_ls_pathogen_module.f90#L15); [`hru_pathogen_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pathogen_output.f90#L35)).

Pathogen applied to plant foliage. No active producer exists for `apply_plt` in SWAT+ `dev` (`9ad57fee`), so it retains its zero default. Before dev `bcd424a` this position was printed under the heading `decay_kg/h`.

**Unit:** unresolved. The printed heading says `kg/h`, the balance declaration says `kg/ha`, and the underlying constituent state is annotated `cfu`. The inspected code does not establish a consistent conversion between these bases; do not read the printed suffix as a verified per-hour rate.

With no producer it prints `0` in every file. See the [family table](README.md) for the `hru_path_aa.csv` format warning.

[Back to the output table](README.md).
