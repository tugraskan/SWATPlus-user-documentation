---
description: "Pathogen wash-off from foliage to surface soil"
---

# wash_kg/h

**Code reference:** `hpath_bal(j)%path(ipath)%wash` ([`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/path_ls_process.f90#L34-L45)).

[`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/path_ls_process.f90#L34-L45) resets `wash` to zero each day and, when daily precipitation `w%precip >= 2.54` mm, sums the transfer from foliage (`cs_pl(j)%pl_on(ipl)%path(ipath)`) to surface soil (`cs_soil(j)%ly(1)%path(ipath)`) across all plants in the community:

$$P_{\text{wash}} = \sum_{k=1}^{n_{\text{pl}}} \min\!\left(f_{\text{wash}} \, P_{\text{pl},k}, \; P_{\text{pl},k}\right)$$

where $P_{\text{wash}}$ is `hpath_bal%path%wash`, $f_{\text{wash}}$ is the wash-off fraction (`path_db%washoff`), and $P_{\text{pl},k}$ is the foliage pathogen pool on plant $k$ of $n_{\text{pl}}$. It is an internal HRU transfer, not export. Before dev `bcd424a` this position had no printed heading.

**Unit:** unresolved. The printed heading says `kg/h`, the balance declaration says `kg/ha`, and the underlying constituent state is annotated `cfu`. The inspected code does not establish a consistent conversion between these bases; do not read the printed suffix as a verified per-hour rate.

Monthly, yearly and average-annual rows keep this flux as a period total: the period operator (`//` in [`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/output_ls_pathogen_module.f90#L111-L127)) divides only `plant` and `soil`, and the average-annual file divides the summed yearly totals by `time%yrs_prt`. See the [family table](README.md) for the `hru_path_aa.csv` format warning.

[Back to the output table](README.md).
