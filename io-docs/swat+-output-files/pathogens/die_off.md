---
description: "Unheaded net die-off; negative values indicate regrowth"
---

# die_off (unheaded data position 17)

**Code reference:** `hpath_bal(j)%path(ipath)%die_off` ([`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/path_ls_process.f90#L49-L70)).

There is no printed heading for data position 17. `die_off` is the source component name, not a label present in the output header.

After wash-off, [`path_ls_process.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/path_ls_process.f90#L49-L70) updates foliage (`cs_pl(j)%pl_on(ipl)%path(ipath)`) across all plants in the community and surface soil (`cs_soil(j)%ly(1)%path(ipath)`) using temperature-adjusted net die-off minus regrowth rates, clamping each pool at `0` and `conc_min`, and records the combined pool change:

$$P_{\text{die-off}} = \left(P_{\text{soil},1}^{\text{init}} - P_{\text{soil},1}^{\text{end}}\right) + \sum_{k=1}^{n_{\text{pl}}} \left(P_{\text{pl},k}^{\text{init}} - P_{\text{pl},k}^{\text{end}}\right)$$

where $P_{\text{die-off}}$ is `hpath_bal%path%die_off`, $P_{\text{soil},1}^{\text{init}}$ and $P_{\text{soil},1}^{\text{end}}$ are the surface-soil pathogen pools before and after the soil die-off/regrowth step, and $P_{\text{pl},k}^{\text{init}}$ and $P_{\text{pl},k}^{\text{end}}$ are the foliage pathogen pools before and after the foliage die-off/regrowth step for each plant $k$ of $n_{\text{pl}}$. Positive values indicate net loss; negative values indicate net regrowth. It is distinct from wash-off between plant and soil.

**Unit:** unresolved. The balance declaration says `kg/ha` while the constituent pathogen state is annotated `cfu`; no consistent conversion was established. The neighboring printed `kg/h` suffix does not establish a physical unit for this unheaded value.

The period-averaging operator (`//` in [`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pathogen_module.f90#L104-L110)) assigns only `plant` and `soil`; all other result components retain their zero defaults. Monthly, yearly, and average-annual files therefore print `0` in this position. See the [family table](README.md) for the 18-value/15-heading mismatch and `hru_path_aa.csv` format warning.

[Back to the output table](README.md).
