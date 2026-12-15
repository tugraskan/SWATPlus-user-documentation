---
description: "Record name"
---

# name

**Code reference:** `ctbl(ictbl)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_conditions_module.f90#L29)).

Primary key identifying each release condition table. In [`res_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_read.f90#L121-L125), SWAT+ matches `name` against [rel](../reservoir.res/rel.md) in [**reservoir.res**](../reservoir.res/) whenever `rel` begins with `ctbl_`.
