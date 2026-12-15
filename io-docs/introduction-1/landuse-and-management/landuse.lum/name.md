---
description: Name of the land use and management record
---

# name (landuse.lum)

**Code reference:** `lum(ilu)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/landuse_data_module.f90#L6), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/landuse_read.f90#L56)).

Unique character string (`len=40`, default `""`) identifying the land use and management record. This name is a primary key referenced by [lu\_mgt](../../hydrologic-response-units/hru-data.hru/lu_mgt.md) in [**hru-data.hru**](../../hydrologic-response-units/hru-data.hru/README.md). All names in `landuse.lum` must be unique.
