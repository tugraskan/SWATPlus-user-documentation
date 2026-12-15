---
description: "Name of the constituent input record (cs_res) linked to this reservoir"
---

# cs

**Code reference:** `res_dat_c_cs(ires)%cs` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/reservoir_data_module.f90#L21)).

Foreign key referencing [name](../cs_res/name.md) in [**cs\_res**](../cs_res/). In [`res_read_salt_cs.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_read_salt_cs.f90#L56-L57), SWAT+ matches this name to set `res_dat(ires)%cs`, which is used by [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_initial.f90#L149-L159) to initialize constituent concentrations and by [`res_control.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_control.f90#L230) during daily constituent routing.
