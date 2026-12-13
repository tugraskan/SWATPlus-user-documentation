---
description: "Outgoing dissolved oxygen"
---

# dox

**Code reference:** `ht1%dox` ([daily writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydout_output.f90#L22); [declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L44)).

Outgoing dissolved oxygen.

**Unit:** kg.

Daily volume and constituent mass values are added into monthly and yearly totals; the average-annual record divides accumulated volume and masses by `time%yrs_prt`. The [hydrograph operators](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L1339-L1491) combine temperature by water-volume weighting, and division by years leaves temperature unchanged. Note that for full HRUs, [`hru_hyds.f90#L76-L82`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_hyds.f90#L76-L82) multiplies `doxq` (`mg/L`) by `1 / (1000 * flo)` rather than `flo / 1000`, so HRU-derived `dox` values are scaled down by `10^6 * flo^2` relative to mass in `kg`.

[Back to the output table](README.md).
