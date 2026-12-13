---
description: "Pesticide database record identifier in pest.com"
---

# ipestcom\_db

**Code reference:** `ipestcom_db` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read.f90#L32), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/recall_read.f90#L225)).

Integer pesticide database identifier (`0` by default) read on its own row before each block of recall entries in `pest.com`.

*(Note: In SWAT+ main (6f515368) and dev (9ad57fee), this column is parsed into memory but is not used in simulation calculations).*
