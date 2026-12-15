---
description: "Recall object type; absent from basin data rows"
---

# type

**Code reference:** `ob(iob)%typ` ([individual writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_output.f90#L23); [basin writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_recall_output.f90#L23)).

Recall object type (`recall`); absent from `basin_psc_*` data rows, which leave the sixth header entry (`rec_hdr_time%blank`) empty and shift `flo` into column 6. In `recall_aa.csv`, omitting `time%yrc` shifts `ob(iob)%typ` into column 5 under `name` ([`recall_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/recall_output.f90#L60)).

This identifier has no physical unit.

Individual recall records write six identifying values (five in `recall_aa.csv`). Basin records write five: `jday`, `mon`, `day`, `yr`, and the basin `name`, followed directly by the hydrograph. See the [family warning](README.md) for CSV-specific shifts.

[Back to the Individual Recall schema](individual-recall.md); [Basin Recall schema](basin-recall.md).
