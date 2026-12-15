---
description: "Day of year"
---

# jday

**Code reference:** `shf_db(idlsu)%jday` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hydrograph_module.f90#L1201)).

Day-of-year value matched together with the channel number in [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_temp.f90#L386-L396) (read by [`shade_factor_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/shade_factor_read.f90#L50)). In the file-based shading branch, day `366` sets `ssff = 0.5` rather than performing a row lookup. Because `w_temp(0)%sf_on` remains `0`, source reading indicates this branch is not reached at `5d5a7a53`.
