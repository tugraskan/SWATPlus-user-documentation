---
description: "Soil diagnostic with no identified producer"
---

# soil_kg/h

**Code reference:** `hpath_bal(j)%path(ipath)%soil` ([`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pathogen_module.f90#L9)).

No active producer for this balance component exists in SWAT+ `dev` (`aa4179fe`). It retains its declared zero default (`0.`) and does not report the live soil pathogen pool `cs_soil(j)%ly(1)%path(ipath)`, which is updated separately ([`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/path_ls_process.f90#L61-L68)).

At startup, SWAT+ copies the configured initial soil value into `cs_soil(ihru)%ly(1)%path(ipath)` and sets deeper layers to zero ([`pathogen_init.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pathogen_init.f90#L74-L81)).

**Unit:** unresolved. The printed heading says `kg/h`, the balance declaration says `kg/ha`, and the underlying constituent state is annotated `cfu`. The inspected code does not establish a consistent conversion between these bases; do not read the printed suffix as a verified per-hour rate.

Only `plant` and `soil` are assigned by the period-averaging operator (`//` in [`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pathogen_module.f90#L104-L110)), so this field stays `0` across daily, monthly, yearly, and average-annual files. See the [family table](README.md) for layout and `hru_path_aa.csv` format limitations.

[Back to the output table](README.md).
