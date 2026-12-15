---
description: "Manning's n roughness coefficient for the main channel"
---

# n

**Code reference:** `ch_hyd(ich)%n` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L78)).

Manning's n roughness coefficient for the main channel (struct default `0.05`). Values are clamped to `[0.01, 0.70]` in [`ch_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_hyd.f90#L54-L55).
