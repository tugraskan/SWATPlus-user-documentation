---
description: "Sediment-associated pathogen diagnostic, conditionally updated"
---

# sed_kg/h

**Code reference:** `hpath_bal(j)%path(ipath)%sed` ([`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_runoff.f90#L30-L38)).

When the enrichment ratio `enratio > 0.`, [`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_runoff.f90#L30-L38) computes sediment-associated pathogen loss from the surface soil layer, caps it to the remaining pool and floors it at zero:

$$P_{\text{sed}} = \max\!\left(\min\!\left(0.0001 \cdot \frac{(1 - K_{d}) \, P_{\text{soil},1} \, E_r}{w_{\text{conv},1}} \cdot \frac{Y_{\text{sed}}}{A_{\text{hru}} + 10^{-6}}, \; P_{\text{soil},1}\right), \; 0\right)$$

where:
- $P_{\text{sed}}$ is the sediment-associated pathogen diagnostic (`hpath_bal%path%sed`),
- $K_{d}$ is the partitioning coefficient (`path_db%kd`),
- $P_{\text{soil},1}$ is the surface-layer pathogen state (`cs_soil(j)%ly(1)%path(ipath)`) after the surface-runoff subtraction,
- $E_r$ is the sediment enrichment ratio (`enratio`),
- $w_{\text{conv},1}$ is the layer-1 soil mass conversion weight (`soil(j)%phys(1)%conv_wt`),
- $Y_{\text{sed}}$ is daily HRU sediment yield (`sedyld`, metric tons), and
- $A_{\text{hru}}$ is HRU area (`area_ha`, ha).

The zero floor matters when `kd > 1`, where `1 - kd` is negative; SWAT+ dev before `4635539` let that negative loss add to the soil pool. The routine does not reset `sed` when `enratio <= 0.`, so days without erosion retain the previous day's value, and that repeated value is added into monthly, yearly and average-annual totals.

**Unit:** unresolved. The printed heading says `kg/h`, the balance declaration says `kg/ha`, and the underlying constituent state is annotated `cfu`. The inspected code does not establish a consistent conversion between these bases; do not read the printed suffix as a verified per-hour rate.

Monthly, yearly and average-annual rows keep this flux as a period total: the period operator (`//` in [`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_ls_pathogen_module.f90#L111-L127)) divides only `plant` and `soil`, and the average-annual file divides the summed yearly totals by `time%yrs_prt`. See the [family table](README.md) for the `hru_path_aa.csv` format warning.

[Back to the output table](README.md).
