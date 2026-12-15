---
description: "GIS ID used by the report level"
---

# gis_id

**Code reference:** `ob(iob)%gis_id` ([HRU](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_output.f90#L90); [HRU-LTE](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_lte_output.f90#L44); [LSU](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/lsu_output.f90#L118)), `"       1"` ([Basin](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_output.f90#L92)).

Full HRU and HRU-LTE rows use their respective object's GIS ID. Landscape-unit rows use the GIS ID of the routing-unit object at the landscape definition's position. Basin rows write `1`. [Landscape-unit and basin contributors](plant-weather-output.md#landscape-unit-and-basin-contributors)

This field has no physical unit in the output table.

[Back to the plant and weather schema](plant-weather-output.md).
