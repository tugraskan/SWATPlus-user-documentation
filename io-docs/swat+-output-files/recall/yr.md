---
description: "Year"
---

# yr

**Code reference:** `time%yrc` ([individual writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_output.f90#L23); [basin writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_recall_output.f90#L23)).

Calendar year. In `recall_aa.csv`, [`recall_output.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/recall_output.f90#L60) omits `time%yrc` from the data row, writing `name` in column 4 under the `yr` heading; `recall_aa.txt` and all `basin_psc_*` files include `time%yrc`.

This identifier has no physical unit.

Individual recall records write six identifying values (five in `recall_aa.csv`). Basin records write five: `jday`, `mon`, `day`, `yr`, and the basin `name`, followed directly by the hydrograph. See the [family warning](README.md) for CSV-specific shifts.

[Back to the Individual Recall schema](individual-recall.md); [Basin Recall schema](basin-recall.md).
