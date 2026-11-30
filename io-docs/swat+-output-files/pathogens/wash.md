---
description: "Unheaded pathogen wash-off from foliage to surface soil"
---

# wash (unheaded data position 18)

**Code reference:** `hpath_bal(j)%path(ipath)%wash` ([`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/path_ls_process.f90#L36-L47)).

There is no printed heading for data position 18. `wash` is the source component name, not a label present in the output header.

[`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/path_ls_process.f90#L36-L47) resets `wash` to zero each day and, when daily precipitation `w%precip >= 2.54` mm, sums the transfer from foliage (`cs_pl(j)%pl_on(ipl)%path(ipath)`) to surface soil (`cs_soil(j)%ly(1)%path(ipath)`) across all plants in the community:

$$P_{\text{wash}} = \sum_{k=1}^{n_{\text{pl}}} \min\!\left(f_{\text{wash}} \, P_{\text{pl},k}, \; P_{\text{pl},k}\right)$$

where $P_{\text{wash}}$ is `hpath_bal%path%wash`, $f_{\text{wash}}$ is the wash-off fraction (`path_db%washoff`), and $P_{\text{pl},k}$ is the foliage pathogen pool on plant $k$ of $n_{\text{pl}}$. It is an internal HRU transfer, not export. The addition operator omits `wash`, so it is not accumulated across days before the averaging operator discards non-state values.

**Unit:** unresolved. The balance declaration says `kg/ha` while the constituent pathogen state is annotated `cfu`; no consistent conversion was established. The neighboring printed `kg/h` suffix does not establish a physical unit for this unheaded value.

The period-averaging operator (`//` in [`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pathogen_module.f90#L104-L110)) assigns only `plant` and `soil`; all other result components retain their zero defaults. Monthly, yearly, and average-annual files therefore print `0` in this position. See the [family table](README.md) for the 18-value/15-heading mismatch and `hru_path_aa.csv` format warning.

[Back to the output table](README.md).
