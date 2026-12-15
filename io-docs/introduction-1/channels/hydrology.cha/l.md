---
description: "Length of the main channel within the subbasin"
---

# l

**Code reference:** `ch_hyd(ich)%l` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L77)).

Length of the main channel within the subbasin (`km`, struct default `0.1`). Values `<= 0.` are replaced with `0.0010` in [`ch_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_hyd.f90#L56).
