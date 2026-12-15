---
description: "Group label; not read"
---

# group_id

**Code reference:** `split_fields(1)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L185)).

Group label at the start of each line. SWAT+ does not read it; groups are numbered by line order ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L2455-L2458)). *(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
