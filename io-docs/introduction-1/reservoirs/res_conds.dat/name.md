---
description: "Record name"
---

# name

**Code reference:** `ctbl(ictbl)%name` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/reservoir_conditions_module.f90#L29)).

Primary key identifying each release condition table. In [`res_read.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_read.f90#L121-L125), SWAT+ matches `name` against [rel](../reservoir.res/rel.md) in [**reservoir.res**](../reservoir.res/) whenever `rel` begins with `ctbl_`.
