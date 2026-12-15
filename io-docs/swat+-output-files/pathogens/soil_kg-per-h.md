---
description: "Soil diagnostic with no identified producer"
---

# soil_kg/h

**Code reference:** `hpath_bal(j)%path(ipath)%soil` ([`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_ls_pathogen_module.f90#L9)).

No active producer for this balance component exists in SWAT+ `dev` (`5d5a7a53`). It retains its declared zero default (`0.`) and does not report the live soil pathogen pool `cs_soil(j)%ly(1)%path(ipath)`, which is updated separately ([`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/path_ls_process.f90#L59-L66)).

At startup, SWAT+ copies the configured initial soil value into `cs_soil(ihru)%ly(1)%path(ipath)` and sets deeper layers to zero ([`pathogen_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pathogen_init.f90#L74-L81)).

**Unit:** unresolved. The printed heading says `kg/h`, the balance declaration says `kg/ha`, and the underlying constituent state is annotated `cfu`. The inspected code does not establish a consistent conversion between these bases; do not read the printed suffix as a verified per-hour rate.

With no producer it prints `0` in every file. See the [family table](README.md) for layout and `hru_path_aa.csv` format limitations.

[Back to the output table](README.md).
