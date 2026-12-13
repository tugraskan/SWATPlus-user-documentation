---
description: Pesticide constituent name in recall_db.rec
---

# pest\_name

**Code reference:** `recall_db(i)%pest` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_module.f90#L8), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recalldb_read.f90#L49)).

Pesticide constituent-group name (`character(len=25)`) associated with this recall database record.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
