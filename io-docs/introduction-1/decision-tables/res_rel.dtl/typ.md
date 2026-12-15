---
description: "Action type, normally release"
---

# typ

**Code reference:** `dtbl_res(i)%act(iac)%typ` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/conditional_module.f90#L17)).

Use `release` for reservoir release actions. The reader uses the type to resolve named `weir` and `meas` records. The release calculation uses the option to select the equation after the row is eligible. [`dtbl_res_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/dtbl_res_read.f90#L76-L97) · [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_hydro.f90#L87-L106)
