---
description: Name of the hydrology record
---

# name (hydrology.hyd)

**Code reference:** `hyd_db(ithyd)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrology_data_module.f90#L7)).

Name of the hydrology record (up to 16 characters), as referenced by [hydro](../../hydrologic-response-units/hru-data.hru/hydro.md) in `hru-data.hru`. An unmatched name leaves the HRU on the built-in record. The warning identifies the file as `hydrograph.hyd`. [`hru_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_read.f90#L141-L148) · [`topohyd_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/topohyd_init.f90#L25-L36)
