---
description: "Plant-application component under a mismatched decay heading"
---

# decay_kg/h

**Code reference:** `hpath_bal(j)%path(ipath)%apply_plt` ([`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pathogen_module.f90#L15); [`hru_pathogen_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_pathogen_output.f90#L35)).

Despite the printed `decay_kg/h` heading, data position 15 writes `apply_plt` (plant application). Actual net die-off is written without a heading in data position 17; see [die_off](die_off.md). No active producer exists for `apply_plt` in SWAT+ `dev` (`aa4179fe`), so it retains its zero default across all intervals.

**Unit:** unresolved. The printed heading says `kg/h`, the balance declaration says `kg/ha`, and the underlying constituent state is annotated `cfu`. The inspected code does not establish a consistent conversion between these bases; do not read the printed suffix as a verified per-hour rate.

The period-averaging operator (`//` in [`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pathogen_module.f90#L104-L110)) assigns only `plant` and `soil`; all other result components retain their zero defaults. See the [family table](README.md) for the 18-value/15-heading mismatch and `hru_path_aa.csv` format warning.

[Back to the output table](README.md).
