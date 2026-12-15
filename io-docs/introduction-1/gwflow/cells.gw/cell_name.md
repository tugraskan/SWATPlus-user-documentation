---
description: "Cell name for output"
---

# cell_name

**Code reference:** `cell_name(i)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_module.f90#L50), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L447)).

Cell name, written in the `name` column of per-cell GWFlow output ([`gwflow_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_output.f90#L1196-L1198)). SWAT+ keeps the first 16 characters. It cannot contain spaces, because fields are split on spaces. SWAT+ Editor writes names such as `cell0001`.
