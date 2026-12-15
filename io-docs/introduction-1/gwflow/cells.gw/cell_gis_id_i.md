---
description: "GIS identifier written to per-cell output"
---

# cell_gis_id(i)

**Code reference:** `cell_gis_id(i)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L49), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L448)).

GIS identifier of the cell's polygon. SWAT+ writes it in the `gis_id` column of per-cell GWFlow output ([`gwflow_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1194)); it does not affect the simulation.
