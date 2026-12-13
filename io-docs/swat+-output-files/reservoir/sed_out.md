---
description: "Bulk sediment export calculated before the water-release cap"
---

# sed_out

**Code reference:** `res_out_d(j)%sed` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L35)).

Bulk sediment release calculated by the decision-table branch. On SWAT+ dev it is the stored concentration (after settling, if the concentration exceeded the equilibrium threshold) times the release, capped at the stored mass. (On SWAT+ main it was calculated only above the threshold.) The sediment load uses the smoothed water release before the water balance caps it. The alternate release branch leaves the load at zero. [Release paths](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_control.f90#L126-L175), [Sediment calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_sediment.f90#L17-L61)

**Unit:** tons.

Monthly and yearly records sum the daily loads. The average-annual record divides the accumulated loads by the number of printed years. See [sediment and particle sizes](README.md#sediment-and-particle-sizes).

[Back to the output table](README.md).
