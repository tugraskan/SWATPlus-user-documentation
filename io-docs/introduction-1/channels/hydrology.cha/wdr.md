---
description: "Ratio of channel width to depth"
---

# wdr

**Code reference:** `ch_hyd(ich)%wdr` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L80)).

Ratio of channel width to depth (`m/m`, struct default `6.0`). Values `<= 0.` are replaced with `3.5` in [`ch_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_hyd.f90#L57). In SWAT+ dev (`5d5a7a53`), `wdr` is not used downstream after being read.
