---
description: "GIS identifier of the receiving object"
---

# gis_id

**Code reference:** `ob(iob)%gis_id` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L357)).

GIS identifier of the receiving object.

Position 6 of the incoming data prefix carries this value. Each row in the dormant writer represents one incoming connection of the receiving object. [Data write](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hcsin_output.f90#L22)

This field has no physical unit.

The pinned source has no active call to this report writer. See the [family status and layouts](README.md).
