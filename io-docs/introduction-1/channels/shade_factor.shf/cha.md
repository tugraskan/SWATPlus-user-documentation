---
description: "Channel (reach) identifier for the shading entry"
---

# cha

**Code reference:** `shf_db(idlsu)%cha` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L1202)).

This integer identifies the specific channel reach (`ich`). It is matched alongside `jday` in [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_temp.f90#L391) (read by [`shade_factor_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/shade_factor_read.f90#L50)). Because `w_temp(0)%sf_on` remains `0`, source reading indicates this lookup is not reached at `5d5a7a53`.
