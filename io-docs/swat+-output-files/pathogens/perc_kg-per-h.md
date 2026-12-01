---
description: "Pathogen removed from soil layer 1 by the percolation calculation"
---

# perc_kg/h

**Code reference:** `hpath_bal(j)%path(ipath)%perc1` ([`path_ls_swrouting.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/path_ls_swrouting.f90#L24-L28)).

Before runoff and decay run on each day, [`path_ls_swrouting.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/path_ls_swrouting.f90#L24-L28) computes pathogen removal from soil layer 1 by percolation and subtracts it from `cs_soil(j)%ly(1)%path(ipath)` without adding it to any deeper layer:

$$P_{\text{perc}} = \max\!\left(\min\!\left(\frac{K_{d} \, P_{\text{soil},1} \, Q_{\text{prk},1}}{(w_{\text{conv},1} / 1000) \, C_{\text{perc}}}, \; P_{\text{soil},1}\right), \; 0\right)$$

where:
- $P_{\text{perc}}$ is the layer-1 percolation diagnostic (`hpath_bal%path%perc1`),
- $K_{d}$ is the partitioning coefficient (`path_db%kd`),
- $P_{\text{soil},1}$ is the surface-layer pathogen state (`cs_soil(j)%ly(1)%path(ipath)`),
- $Q_{\text{prk},1}$ is percolation out of layer 1 (`soil(j)%ly(1)%prk`, mm),
- $w_{\text{conv},1}$ is the layer-1 conversion weight (`soil(j)%phys(1)%conv_wt`), and
- $C_{\text{perc}}$ is the pathogen percolation coefficient (`path_db%perco`).

The separate HRU recharge hydrograph writes zero into its pathogen slot ([`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_hyds.f90#L111-L113)).

**Unit:** unresolved. The printed heading says `kg/h`, the balance declaration says `kg/ha`, and the underlying constituent state is annotated `cfu`. The inspected code does not establish a consistent conversion between these bases; do not read the printed suffix as a verified per-hour rate.

The period-averaging operator (`//` in [`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_ls_pathogen_module.f90#L104-L110)) assigns only `plant` and `soil`; all other result components retain their zero defaults. Monthly, yearly, and average-annual files therefore print `0` in this column. See the [family table](README.md) for the 18-value/15-heading mismatch and `hru_path_aa.csv` format warning.

[Back to the output table](README.md).
