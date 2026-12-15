---
description: "ID of the object"
---

# unit

**Code reference:** `j` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_output.f90#L11)).

ID of the object.

This field has no physical unit in the output table.

For individual files, this is the reservoir index `j`. Basin files write `ires` after the reservoir loop finishes, so the value is the reservoir count plus one (`sp_ob%res + 1`). [Individual writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_output.f90#L20), [Basin loop and writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_reservoir_output.f90#L21-L39)

[Back to the output table](README.md).
