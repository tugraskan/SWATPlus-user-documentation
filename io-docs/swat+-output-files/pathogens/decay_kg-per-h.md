---
description: "Net pathogen die-off; negative values indicate regrowth"
---

# decay_kg/h

**Code reference:** `hpath_bal(j)%path(ipath)%die_off` ([`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/path_ls_process.f90#L47-L68)).

After wash-off, [`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/path_ls_process.f90#L47-L68) updates foliage (`cs_pl(j)%pl_on(ipl)%path(ipath)`) across all plants in the community and surface soil (`cs_soil(j)%ly(1)%path(ipath)`) using temperature-adjusted net die-off minus regrowth rates, clamping each pool at `0` and `conc_min`, and records the combined pool change:

$$P_{\text{die-off}} = \left(P_{\text{soil},1}^{\text{init}} - P_{\text{soil},1}^{\text{end}}\right) + \sum_{k=1}^{n_{\text{pl}}} \left(P_{\text{pl},k}^{\text{init}} - P_{\text{pl},k}^{\text{end}}\right)$$

where $P_{\text{die-off}}$ is `hpath_bal%path%die_off`, $P_{\text{soil},1}^{\text{init}}$ and $P_{\text{soil},1}^{\text{end}}$ are the surface-soil pathogen pools before and after the soil die-off/regrowth step, and $P_{\text{pl},k}^{\text{init}}$ and $P_{\text{pl},k}^{\text{end}}$ are the foliage pathogen pools before and after the foliage die-off/regrowth step for each plant $k$ of $n_{\text{pl}}$. Positive values indicate net loss; negative values indicate net regrowth. It is distinct from wash-off between plant and soil. Before dev `bcd424a` this position had no printed heading, and the `decay_kg/h` heading sat over `apply_plt` (now [applt_kg/h](applt_kg-per-h.md)).

**Unit:** unresolved. The printed heading says `kg/h`, the balance declaration says `kg/ha`, and the underlying constituent state is annotated `cfu`. The inspected code does not establish a consistent conversion between these bases; do not read the printed suffix as a verified per-hour rate.

Monthly, yearly and average-annual rows keep this flux as a period total: the period operator (`//` in [`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_ls_pathogen_module.f90#L111-L127)) divides only `plant` and `soil`, and the average-annual file divides the summed yearly totals by `time%yrs_prt`. See the [family table](README.md) for the `hru_path_aa.csv` format warning.

[Back to the output table](README.md).
