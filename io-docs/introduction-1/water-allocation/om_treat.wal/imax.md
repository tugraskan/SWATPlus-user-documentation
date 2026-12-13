---
description: "Number of records"
---

# imax

**Code reference:** `imax / db_mx%om_treat` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/om_treat_read.f90#L15), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/om_treat_read.f90#L34)).

Number of organic/mineral records in `om_treat.wal` (stored in `db_mx%om_treat`). Used to allocate `wtp_om_treat` and `om_treat_name` and to bound name-crosswalk searches.
