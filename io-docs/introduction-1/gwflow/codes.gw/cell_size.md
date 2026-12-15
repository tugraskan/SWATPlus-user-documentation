---
description: "Cell size; not used by the model"
---

# cell_size

**Code reference:** `cell_size` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L70), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L237)).

Side length of a structured-grid cell. SWAT+ Editor writes it for structured grids and 0 otherwise.

*(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).* Cell areas come from the `area` column of [cells.gw](../cells.gw/area.md).
