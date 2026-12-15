---
description: Channel (stream) order
---

# order

**Code reference:** `sd_chd(idb)%order` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sd_channel_module.f90#L20)).

Order of the channel in the stream network. SWAT+ copies it to each channel at the start of the simulation and uses it in the channel sediment routine. Decision tables can test the channel order in conditions and change it with actions.
