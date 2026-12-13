---
description: "Stored sediment"
---

# sed_stor

**Code reference:** `wet(j)%sed` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrograph_module.f90#L35)).

Bulk sediment in the storage hydrograph after settling or flushing. The low-volume branch clears the stored mass before the controller checks for a flush. [Settling](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_sediment.f90#L17-L53), [Flushing](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wetland_control.f90#L227-L236)

**Unit:** tons.

See [sediment and particle sizes](README.md#sediment-and-particle-sizes) and [reporting periods](README.md#how-to-read-the-reporting-periods).

[Back to the output table](README.md).
