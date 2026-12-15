---
description: "Average longitudinal slope of the main channel"
---

# s

**Code reference:** `ch_hyd(ich)%s` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L76)).

Average longitudinal slope of the main channel (`m/m`, struct default `0.01`). Values `<= 0.` are replaced with `0.0001` in [`ch_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_hyd.f90#L53).
