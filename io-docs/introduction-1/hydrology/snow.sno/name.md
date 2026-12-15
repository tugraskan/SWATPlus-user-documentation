---
description: Name of the snow record
---

# name (snow.sno)

**Code reference:** `snodb(isno)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_module.f90#L73)).

Name of the snow record (up to 40 characters), as referenced by [snow](../../hydrologic-response-units/hru-data.hru/snow.md) in `hru-data.hru`. The HRU uses the built-in record if the name is unmatched. SWAT+ logs an unmatched name unless it is `null`. [`hru_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_read.f90#L159-L166) · [`topohyd_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/topohyd_init.f90#L48-L52)
