---
description: "Number of records"
---

# imax

**Code reference:** `imax / db_mx%om_src` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/om_osrc_read.f90#L15), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/om_osrc_read.f90#L34)).

Number of organic/mineral records in `om_osrc.wal` (stored in `db_mx%om_src`). Used to allocate `osrc_om` and `om_osrc_name` and to bound name-crosswalk searches.
