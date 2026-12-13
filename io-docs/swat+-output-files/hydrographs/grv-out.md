---
description: "Outgoing gravel"
---

# grv

**Code reference:** `ht1%grv` ([daily writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydout_output.f90#L22); [declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L50)).

Outgoing gravel.

**Unit:** tons.

Daily volume and constituent mass values are added into monthly and yearly totals; the average-annual record divides accumulated volume and masses by `time%yrs_prt`. The [hydrograph operators](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L1339-L1491) combine temperature by water-volume weighting, and division by years leaves temperature unchanged. No HRU, wetland, reservoir, or channel routine populates gravel in SWAT+ `dev` (`9ad57fee`; [`res_sediment.f90#L52`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_sediment.f90#L52)), so `grv` is non-zero only when supplied by `recall` or `exco` inputs.

[Back to the output table](README.md).
