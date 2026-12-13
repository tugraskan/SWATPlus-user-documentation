---
description: "Pathogen lost in surface runoff, capped at the surface-soil pool"
---

# surq_kg/h

**Code reference:** `hpath_bal(j)%path(ipath)%surq` ([`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_runoff.f90#L22-L28)).

[`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/path_ls_runoff.f90#L22-L28) computes the pathogen lost in surface runoff, caps it at the surface-layer pool, floors it at zero, and subtracts it from `cs_soil(j)%ly(1)%path(ipath)` before sediment-associated transport is calculated:

$$P_{\text{surq}} = \max\!\left(\min\!\left(\frac{K_{d} \, P_{\text{soil},1} \, Q_{\text{surf}}}{\rho_{b,1} \, d_{1} \, K_{d}}, \; P_{\text{soil},1}\right), \; 0\right)$$

where $P_{\text{surq}}$ is `hpath_bal%path%surq`, $K_{d}$ is the partitioning coefficient (`path_db%kd`, which cancels), $P_{\text{soil},1}$ is the surface-layer pathogen state, $Q_{\text{surf}}$ is daily surface runoff (`qday`, mm), $\rho_{b,1}$ is layer-1 bulk density (`soil%phys(1)%bd`) and $d_{1}$ is layer-1 depth (`soil%phys(1)%d`, mm). Because $K_{d}$ appears above and below, a record with `kd = 0` gives `0/0`. SWAT+ dev before `4635539` (including `aa4179fe`) replaced this value with the whole surface-soil pool.

The surface hydrograph writes zero into its pathogen field, so this diagnostic does not measure what the HRU transmits downstream ([`hru_hyds.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_hyds.f90#L94-L96)).

**Unit:** unresolved. The printed heading says `kg/h`, the balance declaration says `kg/ha`, and the underlying constituent state is annotated `cfu`. The inspected code does not establish a consistent conversion between these bases; do not read the printed suffix as a verified per-hour rate.

Monthly, yearly and average-annual rows keep this flux as a period total: the period operator (`//` in [`output_ls_pathogen_module.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_ls_pathogen_module.f90#L111-L127)) divides only `plant` and `soil`, and the average-annual file divides the summed yearly totals by `time%yrs_prt`. See the [family table](README.md) for the `hru_path_aa.csv` format warning.

[Back to the output table](README.md).
