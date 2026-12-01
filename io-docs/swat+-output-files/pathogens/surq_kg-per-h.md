---
description: "Surface-runoff diagnostic overwritten with the nonnegative soil pool"
---

# surq_kg/h

**Code reference:** `hpath_bal(j)%path(ipath)%surq = Max(cs_soil(j)%ly(1)%path(ipath), 0.)` ([`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/path_ls_runoff.f90#L26-L30)).

In [`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/path_ls_runoff.f90#L26-L30), SWAT+ first evaluates and caps a surface-runoff pathogen loss, then immediately overwrites it with the entire nonnegative surface-layer pool and subtracts that amount from `cs_soil(j)%ly(1)%path(ipath)` before computing sediment-associated transport:

$$P_{\text{surq}} = \max\!\left(P_{\text{soil},1},\, 0\right)$$

where $P_{\text{surq}}$ is the printed surface-runoff diagnostic (`hpath_bal%path%surq`) and $P_{\text{soil},1}$ is the surface-layer pathogen state (`cs_soil(j)%ly(1)%path(ipath)`) prior to subtraction. In the preceding lines, `path_db%kd` cancels between numerator and denominator before the overwrite replaces the result.

The surface hydrograph writes zero into its pathogen field, so this diagnostic does not measure what the HRU transmits downstream ([`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L94-L96)).

**Unit:** unresolved. The printed heading says `kg/h`, the balance declaration says `kg/ha`, and the underlying constituent state is annotated `cfu`. The inspected code does not establish a consistent conversion between these bases; do not read the printed suffix as a verified per-hour rate.

The period-averaging operator (`//` in [`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pathogen_module.f90#L104-L110)) assigns only `plant` and `soil`; all other result components retain their zero defaults. Monthly, yearly, and average-annual files therefore print `0` in this column. See the [family table](README.md) for the 18-value/15-heading mismatch and `hru_path_aa.csv` format warning.

[Back to the output table](README.md).
