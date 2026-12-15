---
description: "Decision table name"
---

# name

**Code reference:** `dtbl_res(i)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/conditional_module.f90#L29)).

Decision table name, up to 40 characters. Reservoir and wetland initialization match their release fields to this name; a name that matches nothing gives no warning. A [reservoir.res](../../reservoirs/reservoir.res/README.md) `rel` name starting with `ctbl_` selects a control table instead. The calibration condition `res_typ` also compares against table names, but it looks up the table by reservoir number rather than the reservoir's own table. [`res_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_read.f90#L129-L137) · [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wet_initial.f90#L87-L95)
