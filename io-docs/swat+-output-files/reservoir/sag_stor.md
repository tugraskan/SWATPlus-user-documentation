---
description: "Small aggregate storage in the reservoir"
---

# sag_stor

**Code reference:** `res(j)%sag` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hydrograph_module.f90#L46)).

Small aggregates in the storage hydrograph. The sediment routine clears all six stored size classes when bulk sediment concentration exceeds `nsed`, and a low-volume reset also clears them. When concentration is at or below `nsed` (or on the `ctbl_` branch), size classes are not cleared or deducted on outflow and accumulate across inflows. [Sediment calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_sediment.f90#L17-L53), [Commented-out deductions](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_control.f90#L209-L211), [Low-volume reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_nutrient.f90#L35-L38)

**Unit:** tons.

Storage values are snapshots on the reporting date. See [sediment and particle sizes](README.md#sediment-and-particle-sizes).

[Back to the output table](README.md).
