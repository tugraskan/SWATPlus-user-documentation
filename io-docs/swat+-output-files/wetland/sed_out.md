---
description: "Bulk sediment in the release after settling or flushing"
---

# sed_out

**Code reference:** `wet_out_d(j)%sed` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L35)).

Bulk sediment export: on SWAT+ dev the stored concentration (after settling above the equilibrium threshold) times the release volume, capped at the stored mass; or the replacement load calculated when a nearly dry wetland flushes. The wetland reports the flush mass once. The HRU sediment-yield calculation uses that mass twice. [Settling calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_sediment.f90#L39-L59), [Flush and HRU sediment yield](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wetland_control.f90#L227-L259)

**Unit:** tons.

See [sediment and particle sizes](README.md#sediment-and-particle-sizes) and [reporting periods](README.md#how-to-read-the-reporting-periods).

[Back to the output table](README.md).
