---
description: "Object ID in GIS"
---

# gis_id

**Code reference:** `ob(iob)%gis_id` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L357)).

Object ID in GIS.

This field has no physical unit in the output table.

For individual files, this is the reservoir object's GIS ID. Basin files write the literal placeholder `1`. [Individual writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_output.f90#L20), [Basin writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_reservoir_output.f90#L39)

[Back to the output table](README.md).
